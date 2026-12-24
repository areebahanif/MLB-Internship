
from app.models import User, ProcessingJob
from app.auth import hash_password, create_access_token


# Helper: Create test user
def create_test_user(db, username, email, role="user"):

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


# Helper: Generate JWT token
def get_token(user):

    return create_access_token(user.id)


# 1. Access without token
def test_access_without_token(client):

    response = client.get("/auth/me")

    assert response.status_code == 401


# 2. Access with invalid token
def test_access_with_invalid_token(client):

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": "Bearer invalid-token"
        }
    )

    assert response.status_code == 401


# 3. User cannot access another user's job
def test_user_cannot_access_another_users_job(client, db):

    user1 = create_test_user(
        db, "user1", "user1@example.com"
    )

    user2 = create_test_user(
        db, "user2", "user2@example.com"
    )

    job = ProcessingJob(
        user_id=user2.id,
        filename="video.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    token = get_token(user1)

    response = client.get(
        f"/videos/jobs/{job.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403


# 4. Normal user cannot access admin endpoint
def test_user_cannot_access_admin_endpoint(client, db):

    user = create_test_user(
        db, "normaluser", "normal@example.com"
    )

    token = get_token(user)

    response = client.get(
        "/videos/admin/all-jobs",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403


# 5. Admin can access all users' jobs
def test_admin_can_access_all_jobs(client, db):

    admin = create_test_user(
        db, "admin", "admin@example.com", "admin"
    )

    user1 = create_test_user(
        db, "user1", "user1@example.com"
    )

    user2 = create_test_user(
        db, "user2", "user2@example.com"
    )

    job1 = ProcessingJob(
        user_id=user1.id,
        filename="video1.mp4",
        status="completed"
    )

    job2 = ProcessingJob(
        user_id=user2.id,
        filename="video2.mp4",
        status="completed"
    )

    db.add_all([job1, job2])
    db.commit()

    token = get_token(admin)

    response = client.get(
        "/videos/admin/all-jobs",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    jobs = response.json()

    assert len(jobs) == 2

    assert {job["user_id"] for job in jobs} == {
        user1.id,
        user2.id
    }


# 6. Admin cannot delete another user's job
def test_admin_cannot_delete_another_users_job(client, db):

    admin = create_test_user(
        db, "admin", "admin@example.com", "admin"
    )

    user = create_test_user(
        db, "normaluser", "normal@example.com"
    )

    job = ProcessingJob(
        user_id=user.id,
        filename="video.mp4",
        status="completed"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    job_id = job.id
    token = get_token(admin)

    response = client.delete(
        f"/videos/jobs/{job_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403

    db.expire_all()

    existing_job = db.query(ProcessingJob).filter(
        ProcessingJob.id == job_id
    ).first()

    assert existing_job is not None
