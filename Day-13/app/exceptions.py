import logging

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException


logger = logging.getLogger(__name__)


# Handle HTTP exceptions
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):

    request_id = getattr(request.state, "request_id", "-")

    logger.log(
        logging.ERROR if exc.status_code >= 500 else logging.WARNING,
        "HTTP error: %s",
        exc.detail,
        extra={"request_id": request_id}
    )

    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={
            "success": False,
            "error": exc.detail,
            "request_id": request_id
        }
    )


# Handle request validation errors
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    request_id = getattr(request.state, "request_id", "-")

    errors = [
        {
            "field": ".".join(map(str, error["loc"])),
            "message": error["msg"]
        }
        for error in exc.errors()
    ]

    logger.warning(
        "Request validation failed",
        extra={"request_id": request_id}
    )

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": "Request validation failed",
            "details": errors,
            "request_id": request_id
        }
    )


# Handle unexpected exceptions
async def global_exception_handler(
    request: Request,
    exc: Exception
):

    request_id = getattr(request.state, "request_id", "-")

    logger.error(
        "Unexpected application error: %s",
        type(exc).__name__,
        extra={"request_id": request_id}
    )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal server error",
            "request_id": request_id
        }
    )