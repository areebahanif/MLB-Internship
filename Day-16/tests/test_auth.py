
from app.models import User
from app.auth import verify_password


# 1. Register a new user
def test_register_user(client):

    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert data["role"] == "user"

    assert "hashed_password" not in data
    assert "password" not in data


# 2. Reject duplicate email
def test_register_duplicate_email(client):

    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }

    response = client.post("/auth/register", json=user_data)

    assert response.status_code == 201

    response = client.post(
        "/auth/register",
        json={
            "username": "anotheruser",
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 409


# 3. Verify password hashing
def test_password_is_hashed(client, db):

    password = "password123"

    response = client.post(
        "/auth/register",
        json={
            "username": "hashuser",
            "email": "hash@example.com",
            "password": password
        }
    )

    assert response.status_code == 201

    user = db.query(User).filter(
        User.email == "hash@example.com"
    ).first()

    assert user is not None
    assert user.hashed_password != password

    assert verify_password(
        password,
        user.hashed_password
    )


# 4. Login with correct credentials
def test_login_correct_credentials(client):

    response = client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    response = client.post(
        "/auth/login",
        data={
            "username": "login@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["access_token"]
    assert data["token_type"] == "bearer"


# 5. Login with incorrect password
def test_login_incorrect_password(client):

    response = client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    response = client.post(
        "/auth/login",
        data={
            "username": "login@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401


# 6. Access profile with valid JWT token
def test_profile_with_valid_token(client):

    response = client.post(
        "/auth/register",
        json={
            "username": "profileuser",
            "email": "profile@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    login = client.post(
        "/auth/login",
        data={
            "username": "profile@example.com",
            "password": "password123"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["email"] == "profile@example.com"
    assert "hashed_password" not in response.json()
