import logging
import time
from uuid import uuid4
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app.utils.logger import setup_logging

from app.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler
)


# Initialize logging before loading YOLO model
setup_logging()

from app.routes.video import router as video_router
from app.services.detector import get_model_status

logger = logging.getLogger(__name__)

APP_VERSION = "1.1.0"


# Application startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("AI Video Processing API started")

    yield

    logger.info("AI Video Processing API stopped")


# Create FastAPI application
app = FastAPI(
    title="AI Video Processing API",
    description="YOLO-based video processing API with validation, error handling and logging",
    version=APP_VERSION,
    lifespan=lifespan
)


# Register exception handlers
app.add_exception_handler(
    HTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)


# Request ID and logging middleware
@app.middleware("http")
async def request_logging_middleware(
    request: Request,
    call_next
):

    # Generate unique request ID
    request_id = f"req_{uuid4().hex}"

    request.state.request_id = request_id

    start_time = time.perf_counter()

    logger.info(
        "Request received: %s",
        request.method,
        extra={"request_id": request_id}
    )

    try:
        response = await call_next(request)

    except Exception as exc:
        response = await global_exception_handler(request, exc)

    # Calculate request duration
    duration = time.perf_counter() - start_time

    # Add request ID to response headers
    response.headers["X-Request-ID"] = request_id

    logger.info(
        "Request completed | status=%s | duration=%.3f seconds",
        response.status_code,
        duration,
        extra={"request_id": request_id}
    )

    return response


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
        "model_status": get_model_status(),
        "version": APP_VERSION,
        "message": "API is running successfully"
    }


# Connect video processing routes
app.include_router(video_router)