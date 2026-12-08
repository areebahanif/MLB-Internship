from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.routes import prediction
from app.services.detector import get_model_status

# Create FastAPI application
app = FastAPI(
    title="YOLO Prediction API",
    description="General Object Detection and Custom Signature Detection API",
    version="2.0.0"
)


# Health check endpoint
@app.get("/health")
def health_check():

    model_status = get_model_status()

    healthy = model_status["model_loaded"]

    return JSONResponse(
        status_code=200 if healthy else 503,
        content={
            "status": "healthy" if healthy else "unhealthy",
            **model_status,
            "message": "API is running successfully"
        }
    )


# Connect prediction routes
app.include_router(
    prediction.router,
    tags=["Predictions"]
)