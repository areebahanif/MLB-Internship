import cv2
from pathlib import Path
from uuid import uuid4
from fastapi import UploadFile, HTTPException


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

# Create folders if missing
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Supported video formats
ALLOWED_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv"}

# Maximum file size: 100 MB
MAX_FILE_SIZE = 100 * 1024 * 1024

# Read file in 1 MB chunks
CHUNK_SIZE = 1024 * 1024


# Generate unique job ID
def generate_job_id():
    return uuid4().hex


# Validate and save uploaded video
def save_video(file: UploadFile, job_id: str):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail=(
                "Dear user, no video file was provided. "
                "Please select a video file to upload."
            )
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=415,
            detail=(
                "Dear user, this file format is not supported. "
                "Please upload a video in MP4, AVI, MOV, or MKV format."
            )
        )

    file_path = UPLOAD_DIR / f"{job_id}{extension}"

    file_size = 0

    try:
        with open(file_path, "wb") as buffer:

            while True:

                chunk = file.file.read(CHUNK_SIZE)

                if not chunk:
                    break

                file_size += len(chunk)

                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail=(
                            "Dear user, your video exceeds the maximum "
                            "allowed file size of 100 MB. "
                            "Please upload a smaller video."
                        )
                    )

                buffer.write(chunk)

        if file_size == 0:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Dear user, the uploaded video is empty. "
                    "Please upload a valid video file and try again."
                )
            )

        validate_video(file_path)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    return file_path


# Validate video content
def validate_video(file_path):

    cap = cv2.VideoCapture(str(file_path))

    try:

        if not cap.isOpened():
            raise HTTPException(
                status_code=422,
                detail=(
                    "Dear user, your video is invalid or corrupted. "
                    "Please upload a valid video and try again."
                )
            )

        ret, frame = cap.read()

        if not ret or frame is None:
            raise HTTPException(
                status_code=422,
                detail=(
                    "Dear user, your video contains no readable frames. "
                    "Please upload another valid video."
                )
            )

    finally:
        cap.release()


# Generate output video path
def get_output_path(job_id: str):

    return OUTPUT_DIR / f"{job_id}_processed.mp4"