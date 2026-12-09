from fastapi import FastAPI
from app.routes.video import router as video_router


# Create FastAPI application
app = FastAPI(
    title="AI Video Processing API",
    description="YOLO-based video processing API with background tasks and job tracking",
    version="1.0.0"
)


# Welcome endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Video Processing API"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


# Connect video processing routes
app.include_router(video_router)