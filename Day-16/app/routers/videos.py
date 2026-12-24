
import json
import uuid

from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
    status
)
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.models import User, ProcessingJob
from app.schemas import JobResponse
from app.dependencies import get_current_user, get_admin_user
from app.services.video_processing import process_video


router = APIRouter(
    prefix="/videos",
    tags=["AI Video Processing"]
)


UPLOAD_DIR = Path("uploads")
PROCESSED_DIR = Path("processed")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv"}
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB


# Helper: Get job or return 404
def get_job_or_404(job_id: int, db: Session) -> ProcessingJob:

    job = db.query(ProcessingJob).filter(
        ProcessingJob.id == job_id
    ).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    return job


# Helper: Check job access
def check_job_access(job: ProcessingJob, current_user: User):

    if (
        job.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot access another user's job"
        )


# 1. Upload and Process Video
@router.post(
    "/upload",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED
)
def upload_video(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported video format. Allowed formats: mp4, avi, mov, mkv"
        )

    unique_name = f"{uuid.uuid4().hex}{extension}"

    input_path = UPLOAD_DIR / unique_name

    output_path = PROCESSED_DIR / f"{Path(unique_name).stem}.mp4"

    # Save uploaded video with size validation
    file_size = 0

    try:
        with input_path.open("wb") as buffer:

            while True:
                chunk = file.file.read(1024 * 1024)

                if not chunk:
                    break

                file_size += len(chunk)

                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail="Video size exceeds the 100 MB limit"
                    )

                buffer.write(chunk)

    except HTTPException:
        input_path.unlink(missing_ok=True)
        raise

    except OSError:
        input_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save uploaded video"
        )

    finally:
        file.file.close()

    # Create processing job
    job = ProcessingJob(
        user_id=current_user.id,
        filename=unique_name,
        status="processing"
    )

    try:
        db.add(job)
        db.commit()
        db.refresh(job)

    except SQLAlchemyError:
        db.rollback()
        input_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create processing job"
        )

    # Process video using YOLO
    try:

        result = process_video(
            str(input_path),
            str(output_path)
        )

        job.status = "completed"
        job.result = json.dumps(result)

    except Exception:
        job.status = "failed"

        job.result = json.dumps({
            "error": "Video processing failed"
        })

        output_path.unlink(missing_ok=True)

    # Update job status and result
    try:
        db.commit()
        db.refresh(job)

    except SQLAlchemyError:
        db.rollback()

        input_path.unlink(missing_ok=True)
        output_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update processing job"
        )

    return job


# 2. Get Current User's Jobs
@router.get(
    "/my-jobs",
    response_model=list[JobResponse]
)
def get_my_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return db.query(ProcessingJob).filter(
        ProcessingJob.user_id == current_user.id
    ).order_by(
        ProcessingJob.created_at.desc()
    ).all()


# 3. Get Specific Job
@router.get(
    "/jobs/{job_id}",
    response_model=JobResponse
)
def get_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    job = get_job_or_404(job_id, db)

    check_job_access(job, current_user)

    return job


# 4. Delete Specific Job
@router.delete("/jobs/{job_id}")
def delete_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    job = get_job_or_404(job_id, db)

    # Only the owner can delete a job
    if job.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own jobs"
        )

    input_path = UPLOAD_DIR / job.filename

    output_path = (
        PROCESSED_DIR /
        f"{Path(job.filename).stem}.mp4"
    )

    try:
        db.delete(job)
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete processing job"
        )

    # Delete associated files after successful database deletion
    input_path.unlink(missing_ok=True)
    output_path.unlink(missing_ok=True)

    return {
        "message": "Processing job deleted successfully"
    }


# 5. Admin: Get All Users' Jobs
@router.get(
    "/admin/all-jobs",
    response_model=list[JobResponse]
)
def get_all_jobs(
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):

    return db.query(ProcessingJob).order_by(
        ProcessingJob.created_at.desc()
    ).all()
