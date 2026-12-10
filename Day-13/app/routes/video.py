import logging
import time
from threading import Lock

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Request,
    BackgroundTasks,
    HTTPException
)
from fastapi.responses import FileResponse

from app.services.video_processor import process_video

from app.utils.file_utils import (
    generate_job_id,
    save_video,
    get_output_path
)


# Create API router
router = APIRouter(
    prefix="/video",
    tags=["Video Processing"]
)


# Temporary in-memory job storage
jobs = {}

# Protect shared job data
jobs_lock = Lock()

logger = logging.getLogger(__name__)


# Background video processing task
def run_video_processing(
    job_id,
    input_path,
    output_path,
    confidence,
    request_id
):

    log_context = {
        "request_id": request_id,
        "job_id": job_id
    }

    start_time = time.perf_counter()

    logger.info(
        "Job started | confidence=%.2f",
        confidence,
        extra=log_context
    )

    def update_progress(progress):

        with jobs_lock:
            jobs[job_id]["progress"] = progress

    try:

        # Pass request ID and job ID for inference logging
        statistics = process_video(
            input_path,
            output_path,
            update_progress,
            confidence=confidence,
            request_id=request_id,
            job_id=job_id
        )

        with jobs_lock:
            jobs[job_id].update({
                "status": "completed",
                "progress": 100,
                "statistics": statistics
            })

        logger.info(
            "Video processing completed successfully",
            extra=log_context
        )

    except Exception as exc:

        logger.error(
            "Video processing failed | error_type=%s",
            type(exc).__name__,
            extra=log_context
        )

        with jobs_lock:
            jobs[job_id].update({
                "status": "failed",
                "error": "Video processing failed"
            })

        # Remove incomplete output
        try:
            output_path.unlink(missing_ok=True)

        except OSError:
            logger.warning(
                "Failed to remove incomplete output",
                extra=log_context
            )

    finally:

        duration = time.perf_counter() - start_time

        logger.info(
            "Job ended | duration=%.3f seconds",
            duration,
            extra=log_context
        )


# POST: Upload and process video
@router.post("/process", status_code=202)
def upload_video(
    request: Request,
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    confidence: float = Form(
        default=0.25,
        ge=0.0,
        le=1.0
    )
):

    # Retrieve unique request ID
    request_id = request.state.request_id

    logger.info(
        "Video upload received",
        extra={"request_id": request_id}
    )

    # Generate unique job ID
    job_id = generate_job_id()

    # Validate and save uploaded video
    input_path = save_video(file, job_id)

    logger.info(
        "Video validation successful",
        extra={
            "request_id": request_id,
            "job_id": job_id
        }
    )

    # Generate output path
    output_path = get_output_path(job_id)

    # Create job
    with jobs_lock:
        jobs[job_id] = {
            "job_id": job_id,
            "filename": file.filename,
            "confidence": confidence,
            "status": "processing",
            "progress": 0,
            "statistics": None,
            "error": None
        }

    # Start background processing
    background_tasks.add_task(
        run_video_processing,
        job_id,
        input_path,
        output_path,
        confidence,
        request_id
    )

    return {
        "success": True,
        "request_id": request_id,
        "job_id": job_id,
        "confidence": confidence,
        "status": "processing",
        "message": "Video processing started"
    }


# GET: Check processing status
@router.get("/status/{job_id}")
def get_video_status(job_id: str):

    with jobs_lock:

        if job_id not in jobs:
            raise HTTPException(
                status_code=404,
                detail="Job ID not found"
            )

        return jobs[job_id].copy()


# GET: Download processed video
@router.get("/result/{job_id}")
def get_video_result(job_id: str):

    with jobs_lock:

        if job_id not in jobs:
            raise HTTPException(
                status_code=404,
                detail="Job ID not found"
            )

        job = jobs[job_id].copy()

    if job["status"] == "failed":
        raise HTTPException(
            status_code=500,
            detail=job["error"]
        )

    if job["status"] != "completed":
        raise HTTPException(
            status_code=409,
            detail="Video processing is not completed yet"
        )

    output_path = get_output_path(job_id)

    if not output_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Processed video not found"
        )

    return FileResponse(
        path=output_path,
        media_type="video/mp4",
        filename=f"{job_id}_processed.mp4"
    )