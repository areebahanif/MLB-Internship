import logging

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException
from sqlalchemy.exc import SQLAlchemyError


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

    errors = []

    for error in exc.errors():

        field = ".".join(map(str, error["loc"]))
        field_name = str(error["loc"][-1])

        if field_name == "confidence":

            message = (
                "Dear user, please enter a valid confidence "
                "threshold between 0.0 and 1.0."
            )

        elif field_name == "file":

            message = (
                "Dear user, please upload a valid video file "
                "in MP4, AVI, MOV, or MKV format."
            )

        elif field_name == "status":

            message = (
                "Dear user, please select a valid job status: "
                "pending, processing, completed, or failed."
            )

        else:

            message = (
                f"Dear user, please provide a valid value "
                f"for '{field_name}' and try again."
            )

        errors.append({
            "field": field,
            "message": message
        })

    logger.warning(
        "Request validation failed | details=%s",
        errors,
        extra={"request_id": request_id}
    )

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": (
                "Dear user, some of the provided inputs are invalid. "
                "Please review the details and try again."
            ),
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
        exc_info=(type(exc), exc, exc.__traceback__),
        extra={"request_id": request_id}
    )

    if isinstance(exc, SQLAlchemyError):

        message = (
            "Dear user, we are currently unable to access "
            "the processing database. Please try again later."
        )

    else:

        message = (
            "Dear user, something went wrong while processing "
            "your request. Please try again later."
        )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": message,
            "request_id": request_id
        }
    )