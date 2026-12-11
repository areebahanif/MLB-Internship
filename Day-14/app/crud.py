from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models.job import Job


# CREATE - Save a new processing job
def create_job(db: Session, job_id: str, filename: str):
    job = Job(
        job_id=job_id,
        filename=filename,
        status="pending"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


# READ - Retrieve all jobs with optional status filtering
def get_jobs(db: Session, status: str = None):
    query = db.query(Job)

    if status is not None:
        query = query.filter(Job.status == status)

    return query.order_by(Job.created_at.desc()).all()


# SEARCH - Retrieve a specific job by Job ID
def get_job(db: Session, job_id: str):
    return db.query(Job).filter(Job.job_id == job_id).first()


# UPDATE - Update processing status and results
def update_job(
    db: Session,
    job_id: str,
    status: str = None,
    processing_time: float = None,
    total_detections: int = None,
    output_file: str = None
):
    job = get_job(db, job_id)

    if job is None:
        return None

    if status is not None:
        job.status = status

        if status in ("completed", "failed"):
            job.completed_at = datetime.now(timezone.utc)

    if processing_time is not None:
        job.processing_time = processing_time

    if total_detections is not None:
        job.total_detections = total_detections

    if output_file is not None:
        job.output_file = output_file

    db.commit()
    db.refresh(job)

    return job


# DELETE - Remove a job record
def delete_job(db: Session, job_id: str):
    job = get_job(db, job_id)

    if job is None:
        return False

    db.delete(job)
    db.commit()

    return True