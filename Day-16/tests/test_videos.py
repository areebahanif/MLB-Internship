
import app.routers.videos as videos

from app.models import User, ProcessingJob
from app.auth import hash_password, create_access_token


# Helper: Create test user
def create_user(db, username, email, role="user"):

    user = User(
        username=username,
        email=email,
        hashed_password=hash_password("password123"),
        role=role
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# Helper: Generate token
def get_user_token(user):

    return create_access_token(user.id)


# 1. Upload without token
def test_upload_without_token(client):

    response = client.post(
        "/videos/upload",
        files={
            "file": ("video.mp4", b"fake video content", "video/mp4")
        }
    )

    assert response.status_code == 401


# 2. Upload valid video
def test_upload_valid_video(
    client, db, monkeypatch, tmp_path
):

    user = create_user(
        db, "uploaduser", "upload@example.com"
    )

    token = get_user_token(user)

    monkeypatch.setattr(videos, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(videos, "PROCESSED_DIR", tmp_path / "processed")

    videos.UPLOAD_DIR.mkdir()
    videos.PROCESSED_DIR.mkdir()

    # Mock YOLO video processing
    def mock_process_video(input_path, output_path):
        return {"detections": []}

    monkeypatch.setattr(
        videos, "process_video", mock_process_video
    )

    response = client.post(
        "/videos/upload",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": ("video.mp4", b"fake video content", "video/mp4")
        }
    )

    assert response.status_code == 201
    assert response.json()["status"] == "completed"


# 3. Reject unsupported video format
def test_upload_invalid_format(client, db):

    user = create_user(
        db, "formatuser", "format@example.com"
    )

    token = get_user_token(user)

    response = client.post(
        "/videos/upload",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": ("document.pdf", b"fake content", "application/pdf")
        }
    )

    assert response.status_code == 400


# 4. Reject oversized video
def test_upload_oversized_video(
    client, db, monkeypatch, tmp_path
):

    user = create_user(
        db, "sizeuser", "size@example.com"
    )

    token = get_user_token(user)

    monkeypatch.setattr(videos, "UPLOAD_DIR", tmp_path)

    monkeypatch.setattr(videos, "MAX_FILE_SIZE", 3)

    response = client.post(
        "/videos/upload",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": ("video.mp4", b"123456", "video/mp4")
        }
    )

    assert response.status_code == 413


# 5. Get current user's jobs
def test_get_my_jobs(client, db):

    user = create_user(
        db, "jobsuser", "jobs@example.com"
    )

    job = ProcessingJob(
        user_id=user.id,
        filename="video.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()

    token = get_user_token(user)

    response = client.get(
        "/videos/my-jobs",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["filename"] == "video.mp4"


# 6. Get jobs without token
def test_get_my_jobs_without_token(client):

    response = client.get("/videos/my-jobs")

    assert response.status_code == 401


# 7. Get specific job
def test_get_specific_job(client, db):

    user = create_user(
        db, "specificuser", "specific@example.com"
    )

    job = ProcessingJob(
        user_id=user.id,
        filename="test.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    token = get_user_token(user)

    response = client.get(
        f"/videos/jobs/{job.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["filename"] == "test.mp4"


# 8. Get non-existing job
def test_get_non_existing_job(client, db):

    user = create_user(
        db, "missinguser", "missing@example.com"
    )

    token = get_user_token(user)

    response = client.get(
        "/videos/jobs/9999",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 404


# 9. Delete own job
def test_delete_own_job(client, db, monkeypatch, tmp_path):

    user = create_user(
        db, "deleteuser", "delete@example.com"
    )

    job = ProcessingJob(
        user_id=user.id,
        filename="delete.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    token = get_user_token(user)

    monkeypatch.setattr(videos, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(videos, "PROCESSED_DIR", tmp_path / "processed")

    videos.UPLOAD_DIR.mkdir()
    videos.PROCESSED_DIR.mkdir()

    response = client.delete(
        f"/videos/jobs/{job.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    assert response.json()["message"] == (
        "Processing job deleted successfully"
    )

    deleted_job = db.query(ProcessingJob).filter(
        ProcessingJob.id == job.id
    ).first()

    assert deleted_job is None


# 10. Delete another user's job
def test_cannot_delete_another_users_job(client, db):

    user1 = create_user(
        db, "deleteuser1", "delete1@example.com"
    )

    user2 = create_user(
        db, "deleteuser2", "delete2@example.com"
    )

    job = ProcessingJob(
        user_id=user2.id,
        filename="other.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    token = get_user_token(user1)

    response = client.delete(
        f"/videos/jobs/{job.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403
