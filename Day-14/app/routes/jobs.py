import logging
from typing import Optional, Literal

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.job_history import JobResponse
from app.crud import get_jobs, get_job, delete_job


router = APIRouter(
    prefix="/jobs",
    tags=["Job History"]
)

logger = logging.getLogger(__name__)


# Allowed job statuses
JobStatus = Literal[
    "pending",
    "processing",
    "completed",
    "failed"
]


# GET: Retrieve all jobs with optional status filtering
@router.get("", response_model=list[JobResponse])
def list_jobs(
    request: Request,
    status: Optional[JobStatus] = None,
    db: Session = Depends(get_db)
):

    jobs = get_jobs(db, status=status)

    logger.info(
        "Job history retrieved | status=%s | total_jobs=%s",
        status or "all",
        len(jobs),
        extra={"request_id": request.state.request_id}
    )

    return jobs


# GET: Retrieve a specific job by Job ID
@router.get("/{job_id}", response_model=JobResponse)
def retrieve_job(
    job_id: str,
    request: Request,
    db: Session = Depends(get_db)
):

    job = get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail=(
                "Dear user, no job was found with the provided "
                "Job ID. Please check your Job ID and try again."
            )
        )

    logger.info(
        "Job record retrieved successfully",
        extra={
            "request_id": request.state.request_id,
            "job_id": job_id
        }
    )

    return job


# DELETE: Remove a job record
@router.delete("/{job_id}")
def remove_job(
    job_id: str,
    request: Request,
    db: Session = Depends(get_db)
):

    job = get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail=(
                "Dear user, no job was found with the provided "
                "Job ID. Please check your Job ID and try again."
            )
        )

    # Prevent deletion during active processing
    if job.status in ("pending", "processing"):
        raise HTTPException(
            status_code=409,
            detail=(
                "Dear user, this job is currently awaiting or "
                "undergoing processing. Please wait until "
                "processing finishes before deleting it."
            )
        )

    if not delete_job(db, job_id):
        raise HTTPException(
            status_code=404,
            detail="Dear user, this job record no longer exists."
        )

    logger.info(
        "Job record deleted successfully",
        extra={
            "request_id": request.state.request_id,
            "job_id": job_id
        }
    )

    return {
        "success": True,
        "job_id": job_id,
        "message": (
            "Dear user, your job record has been "
            "deleted successfully."
        ),
        "request_id": request.state.request_id
    }