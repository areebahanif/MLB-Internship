from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from fastapi.responses import Response
from PIL import Image, UnidentifiedImageError
from io import BytesIO
from typing import Literal
import cv2

from app.services.detector import detect_objects, detect_image
from app.schemas.response import PredictionResponse

router = APIRouter()


# Image validation function
def validate_image(file: UploadFile):

    contents = file.file.read()

    # Check empty file
    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    # Check supported file types
    if file.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=415,
            detail="Unsupported file type. Upload JPG, PNG or WEBP."
        )

    # Check valid image
    try:
        image = Image.open(BytesIO(contents))
        image = image.convert("RGB")
        return image

    except (UnidentifiedImageError, OSError, ValueError,
            Image.DecompressionBombError):

        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image."
        )


# Endpoint 1: JSON prediction
@router.post("/predict", response_model=PredictionResponse)
def predict(
    file: UploadFile = File(...),
    confidence: float = Query(0.25, ge=0, le=1),
    model_type: Literal["general", "custom"] = Query("general")
):

    image = validate_image(file)

    try:
        return detect_objects(
            image,
            confidence,
            model_type
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Object detection failed."
        )


# Endpoint 2: Processed image
@router.post(
    "/predict/image",
    response_class=Response,
    responses={
        200: {"content": {"image/jpeg": {}}}
    }
)
def predict_image(
    file: UploadFile = File(...),
    confidence: float = Query(0.25, ge=0, le=1),
    model_type: Literal["general", "custom"] = Query("general")
):

    image = validate_image(file)

    try:
        processed_image = detect_image(
            image,
            confidence,
            model_type
        )

        success, encoded_image = cv2.imencode(
            ".jpg", processed_image
        )

        if not success:
            raise ValueError("Image encoding failed.")

        return Response(
            content=encoded_image.tobytes(),
            media_type="image/jpeg"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Processed image generation failed."
        )