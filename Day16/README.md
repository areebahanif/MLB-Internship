This project adds authentication and security to the existing FastAPI video processing application. Users can create accounts, log in, upload videos, and manage their processing history.

The application uses JWT authentication and role-based authorization to protect its APIs.
- User registration and login
- Password hashing
- JWT access tokens
- Protected API endpoints
- User profile management
- Video upload and YOLO object detection
- Personal processing history
- Delete own processing jobs
- User and Admin roles
- Admin access to all processing jobs
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Passlib
- OpenCV
- YOLO
- Pytest
```
Day-16/
├── app/
│   ├── routers/
│   │   ├── authentication.py
│   │   ├── users.py
│   │   └── videos.py
│   ├── services/
│   │   └── video_processing.py
│   ├── auth.py
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_authorization.py
│   └── test_videos.py
├── uploads/
├── processed/
├── create_admin.py
├── yolov8n.pt
├── requirements.txt
├── .gitignore
└── README.md
```
Install the required packages:
```
pip install -r requirements.txt
```
A secure secret key was generated using the terminal:
```
python -c "import secrets; print(secrets.token_urlsafe(32))"
```
The generated key was added to the .env file:
```
The generated SECRET_KEY is stored securely in my local .env file and is not shared publicly.
```
The actual secret key is kept private and is not shared or uploaded to GitHub. The .env file is included in .gitignore.
Start the FastAPI server:
```
python -m uvicorn app.main:app --reload
```
Open Swagger UI:

http://127.0.0.1:8000/docs
Method	Endpoint	Description
POST	/auth/register	Register a new user
POST	/auth/login	Login and receive JWT token
GET	/auth/me	View current user profile
Method	Endpoint	Description
POST	/videos/upload	Upload and process a video
GET	/videos/my-jobs	View own processing jobs
GET	/videos/jobs/{job_id}	View a specific job
DELETE	/videos/jobs/{job_id}	Delete own job
GET	/videos/admin/all-jobs	View all users' jobs (Admin only)
Users register with a username, email, and password. Passwords are hashed before being stored in the database.

After successful login, the application generates a JWT access token. Users send this token with their requests to access protected endpoints.
Authentication: Verifies the identity of a user.

Authorization: Determines what an authenticated user is allowed to access.
Normal User:
- Register and log in.
- View their profile.
- Upload and process videos.
- View their own processing history.
- Delete their own jobs.
Admin:
- View processing jobs belonging to all users.
- Access the admin jobs endpoint.
Pytest and FastAPI TestClient were used to test the application.

The following cases were tested:
- User registration
- Login with correct credentials
- Login with incorrect password
- Access without a token
- Access with an invalid token
- User trying to access another user's job
- Normal user trying to access admin endpoints
- Admin accessing all jobs
- Video upload and file validation
- Job retrieval and deletion
Test Results: 22 Passed, 0 Failed

Run the tests using:
```
python -m pytest -v
```
- Passwords are stored as hashes.
- JWT tokens protect authenticated endpoints.
- Role-based access controls user permissions.
- Secret keys are stored in environment variables.
- .env and local database files are excluded from GitHub.
This project combines FastAPI, database integration, JWT authentication, authorization, and YOLO-based video processing to create a secure AI processing API.
