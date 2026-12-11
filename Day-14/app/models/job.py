from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, Float, DateTime
from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    job_id = Column(String(36), primary_key=True, index=True)
    filename = Column(String, nullable=False)
    status = Column(String, default="pending", nullable=False)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    completed_at = Column(DateTime, nullable=True)
    processing_time = Column(Float, nullable=True)
    total_detections = Column(Integer, default=0, nullable=False)
    output_file = Column(String, nullable=True)