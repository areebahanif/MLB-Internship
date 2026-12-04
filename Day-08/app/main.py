
from fastapi import FastAPI
from app.routes import students

# Create FastAPI application
app = FastAPI(
    title="Student Management API",
    description="A simple REST API for managing students",
    version="1.0.0"
)


# GET: Welcome message
@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }


# GET: Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


# Connect student routes
app.include_router(
    students.router,
    prefix="/students",
    tags=["Students"]
)
