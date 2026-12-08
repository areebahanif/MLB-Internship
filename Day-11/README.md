# Day 11 – FastAPI + AI Model Integration

## Project Overview

This project implements an AI-powered object detection REST API using FastAPI and YOLO. It allows users to upload images, select a detection model, adjust the confidence threshold, and receive predictions in JSON or processed image format.

## Models Used

- **General YOLO Model (`yolo11n.pt`):** Pretrained on 80 COCO object classes.
- **Custom YOLO Model (`best_improved.pt`):** Fine-tuned for handwritten signature detection.

The API supports dynamic model selection while keeping one model loaded at a time to reduce memory consumption.

## FastAPI and YOLO Integration

FastAPI handles client requests, image uploads, validation, and API responses. The YOLO model loading and inference logic are implemented separately in `detector.py`.

The application follows this workflow:

**Client → FastAPI → Image Validation → YOLO Model → Inference → JSON/Image Response**

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API and model loading status |
| POST | `/predict` | Returns object detection results in JSON format |
| POST | `/predict/image` | Returns the processed image with bounding boxes |

## How the /predict Endpoint Works

1. Receives an uploaded image.
2. Validates the file type and image content.
3. Loads the selected YOLO model.
4. Performs inference using the specified confidence threshold.
5. Applies bounding box merging for overlapping custom signature detections.
6. Returns detected classes, confidence scores, bounding box coordinates, and total detections.

## Request Format

The API accepts images through `multipart/form-data`.

| Parameter | Type | Description |
|---|---|---|
| file | UploadFile | Input image |
| confidence | Float | Confidence threshold between 0 and 1 (default: 0.25) |
| model_type | String | Select `general` or `custom` |

Supported image formats include JPEG, PNG, and WEBP.

## Response Format

The `/predict` endpoint returns a JSON response containing:

- Detected object class
- Confidence score
- Bounding box coordinates [x1, y1, x2, y2]
- Total number of detections

The `/predict/image` endpoint returns a JPEG image with bounding boxes and confidence labels.

## Example API Response

```json
{
  "detections": [
    {
      "class": "signature",
      "confidence": 0.6568,
      "bbox": [55.0, 63.4, 395.7, 285.3]
    }
  ],
  "total": 1
}
```

## Error Handling

|
