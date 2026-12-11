import logging
import time
from pathlib import Path
from threading import Lock

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Request,
    BackgroundTasks,
    HTTPException,
    Depends
)
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import SessionLocal, get_db
from app.crud import create_job, get_job, update_job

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

logger = logging.getLogger(__name__)

# Temporary storage only for live progress and additional statistics
runtime_jobs = {}
jobs_lock = Lock()


# User-friendly error messages
JOB_NOT_FOUND = (
    "Dear user, no job was found with the provided Job ID. "
    "Please check your Job ID and try again."
)

PROCESSING_FAILED = (
    "Dear user, we could not process your video. "
    "Please upload a valid video and try again."
)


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
            if job_id in runtime_jobs:
                runtime_jobs[job_id]["progress"] = progress

    try:

        # Update database status to processing
        with SessionLocal() as db:
            update_job(
                db,
                job_id,
                status="processing"
            )

        # Process video using YOLO
        statistics = process_video(
            input_path,
            output_path,
            update_progress,
            confidence=confidence,
            request_id=request_id,
            job_id=job_id
        )

        duration = time.perf_counter() - start_time

        # Permanently store processing results
        with SessionLocal() as db:
            update_job(
                db,
                job_id,
                status="completed",
                processing_time=round(duration, 3),
                total_detections=statistics["total_detections"],
                output_file=str(output_path)
            )

        with jobs_lock:
            runtime_jobs[job_id].update({
                "progress": 100,
                "statistics": statistics
            })

        logger.info(
            "Video processing completed and results saved in database",
            extra=log_context
        )

    except Exception:

        duration = time.perf_counter() - start_time

        logger.exception(
            "Video processing failed",
            extra=log_context
        )

        # Save failed job status in database
        try:
            with SessionLocal() as db:
                update_job(
                    db,
                    job_id,
                    status="failed",
                    processing_time=round(duration, 3)
                )

        except Exception:
            logger.exception(
                "Failed to update database job status",
                extra=log_context
            )

        with jobs_lock:
            if job_id in runtime_jobs:
                runtime_jobs[job_id]["error"] = PROCESSING_FAILED

        # Remove incomplete output
        try:
            Path(output_path).unlink(missing_ok=True)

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
    ),
    db: Session = Depends(get_db)
):

    request_id = request.state.request_id

    logger.info(
        "Video upload received",
        extra={"request_id": request_id}
    )

    # Generate unique job ID
    job_id = generate_job_id()

    # Existing validation and file saving
    input_path = save_video(file, job_id)

    logger.info(
        "Video validation successful",
        extra={
            "request_id": request_id,
            "job_id": job_id
        }
    )

    output_path = get_output_path(job_id)

    # Create permanent database record
    try:
        create_job(
            db,
            job_id=job_id,
            filename=file.filename
        )

    except Exception:
        db.rollback()

        logger.exception(
            "Failed to create job in database",
            extra={
                "request_id": request_id,
                "job_id": job_id
            }
        )

        try:
            Path(input_path).unlink(missing_ok=True)
        except OSError:
            logger.warning("Failed to remove uploaded video")

        raise HTTPException(
            status_code=500,
            detail=(
                "Dear user, we could not save your processing job. "
                "Please try again later."
            )
        )

    # Store live processing information
    with jobs_lock:
        runtime_jobs[job_id] = {
            "confidence": confidence,
            "progress": 0,
            "statistics": None,
            "error": None
        }

    logger.info(
        "Job successfully created in database",
        extra={
            "request_id": request_id,
            "job_id": job_id
        }
    )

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
        "status": "pending",
        "message": (
            "Dear user, your video has been uploaded successfully. "
            "Your processing job has been created."
        )
    }


# GET: Check processing status
@router.get("/status/{job_id}")
def get_video_status(
    job_id: str,
    db: Session = Depends(get_db)
):

    # Retrieve permanent job record
    job = get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail=JOB_NOT_FOUND
        )

    with jobs_lock:
        runtime = runtime_jobs.get(job_id, {}).copy()

    statistics = runtime.get("statistics")

    # Retrieve saved statistics after application restart
    if statistics is None and job.status == "completed":
        statistics = {
            "processing_time": job.processing_time,
            "total_detections": job.total_detections
        }

    return {
        "job_id": job.job_id,
        "filename": job.filename,
        "confidence": runtime.get("confidence"),
        "status": job.status,
        "progress": (
            100 if job.status == "completed"
            else runtime.get("progress")
        ),
        "created_at": job.created_at,
        "completed_at": job.completed_at,
        "processing_time": job.processing_time,
        "total_detections": job.total_detections,
        "output_file": job.output_file,
        "statistics": statistics,
        "error": (
            PROCESSING_FAILED
            if job.status == "failed"
            else None
        )
    }


# GET: Download processed video
@router.get("/result/{job_id}")
def get_video_result(
    job_id: str,
    db: Session = Depends(get_db)
):

    job = get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail=JOB_NOT_FOUND
        )

    if job.status == "failed":
        raise HTTPException(
            status_code=500,
            detail=PROCESSING_FAILED
        )

    if job.status != "completed":
        raise HTTPException(
            status_code=409,
            detail=(
                "Dear user, your video is still awaiting or undergoing "
                "processing. Please check its status and try again."
            )
        )

    output_path = Path(
        job.output_file or get_output_path(job_id)
    )

    if not output_path.is_file():
        raise HTTPException(
            status_code=404,
            detail=(
                "Dear user, the processed video is unavailable. "
                "Please upload your video again."
            )
        )

    return FileResponse(
        path=output_path,
        media_type="video/mp4",
        filename=f"{job_id}_processed.mp4"
    )