
# Day-13: API Validation, Error Handling & Logging

## Project Overview

Developed an improved AI Video Processing API using FastAPI, YOLO11n, and OpenCV by extending the Day-12 project with input validation, global exception handling, structured logging, and request tracking.

The objective is to improve API reliability, handle invalid requests gracefully, and simplify debugging.

## Technologies Used

- Python
- FastAPI
- YOLO11n
- OpenCV
- Pydantic
- Uvicorn
- Python Logging
- Swagger UI
- Thunder Client

## API Workflow

Request → Validation → Processing → Logging → Response

## 1. API Validation

The following validations are implemented:

- Maximum video file size of 100 MB.
- Supported video formats: MP4, AVI, MOV, and MKV.
- Empty video file validation.
- Corrupted and unreadable video validation.
- Confidence threshold validation between 0.0 and 1.0.
- Default confidence threshold of 0.25.
- Required request parameter validation using Pydantic.
- Invalid Job ID validation.
- Automatic cleanup of rejected video files.

## 2. Error Handling

Centralized exception handling is implemented to prevent unexpected API crashes and provide meaningful error responses.

Three exception handlers are used:

- HTTP Exception Handler
- Request Validation Exception Handler
- Global Exception Handler

The API handles:

- Unsupported video formats.
- Oversized video files.
- Empty and corrupted videos.
- Missing request parameters.
- Invalid confidence values.
- Invalid Job IDs.
- Video processing failures.
- Unexpected internal server errors.

Each error response includes a success status, error message, and unique Request ID.

## 3. Structured Logging

Python's built-in logging module is used to record application activities in:

    logs/app.log

The following information is recorded:

- Application startup and shutdown.
- YOLO model loading.
- Incoming API requests.
- Unique Request IDs and Job IDs.
- Video upload and validation status.
- HTTP response status codes.
- Processing start and end timestamps.
- Video properties and confidence thresholds.
- Total processed frames and detections.
- Average FPS and processing duration.
- Validation warnings and processing errors.

### Logging Levels

| Level | Purpose |
|-------|---------|
| DEBUG | Detailed debugging information |
| INFO | Normal application activities |
| WARNING | Invalid requests and validation failures |
| ERROR | Processing failures and internal errors |
| CRITICAL | Serious application failures |

The logging system records messages in both the terminal and the log file. Automatic log rotation is configured with a 5 MB file limit and three backup files.

Sensitive information and raw request contents are not intentionally recorded.

## 4. HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 202 | Video accepted for background processing |
| 400 | Empty or invalid video upload |
| 404 | Invalid Job ID or missing output |
| 409 | Video processing not completed |
| 413 | Video exceeds the maximum file size |
| 415 | Unsupported video format |
| 422 | Request validation failure or corrupted video |
| 500 | Internal server or processing error |

## 5. API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome endpoint |
| GET | /health | API and model health status |
| POST | /video/process | Upload and process video |
| GET | /video/status/{job_id} | Check processing progress |
| GET | /video/result/{job_id} | Download processed video |

## 6. Health Check Endpoint

The `/health` endpoint returns the API status, model status, and application version.

Response:

```json
{
  "status": "healthy",
  "model_status": "loaded",
  "version": "1.1.0",
  "message": "API is running successfully"
}
```

## 7. Failed Request Examples

### Example 1: Unsupported File Format

Request: Upload a PNG image instead of a video.

Endpoint: POST /video/process

HTTP Status: 415 Unsupported Media Type

```json
{
  "success": false,
  "error": "Unsupported video format",
  "request_id": "req_913a9eef9e1e4eefbe0f18f99afadb10"
}
```

### Example 2: Maximum File Size Exceeded

Request: Upload a video larger than 100 MB.

Endpoint: POST /video/process

HTTP Status: 413 Payload Too Large

```json
{
  "success": false,
  "error": "Video exceeds 100 MB limit",
  "request_id": "req_98788be2f2e245e881e0dfd223733e92"
}
```

### Example 3: Invalid Confidence Threshold

Request: Upload a valid video with confidence set to 1.5.

Endpoint: POST /video/process

HTTP Status: 422 Unprocessable Entity

```json
{
  "success": false,
  "error": "Request validation failed",
  "details": [
    {
      "field": "body.confidence",
      "message": "Input should be less than or equal to 1"
    }
  ],
  "request_id": "req_cc0e468beafa412d92682720ee933881"
}
```

## 8. API Testing Results

The API was tested using Swagger UI and Thunder Client.

| Test Case | HTTP Status | Result |
|-----------|-------------|--------|
| Health endpoint | 200 | Passed |
| Valid video upload | 202 | Passed |
| Processing status | 200 | Passed |
| Processed video download | 200 | Passed |
| Unsupported file format | 415 | Passed |
| Maximum file size validation | 413 | Passed |
| Corrupted video | 422 | Passed |
| Empty video file | 400 | Passed |
| Empty request | 422 | Passed |
| Invalid confidence value | 422 | Passed |
| Invalid Job ID | 404 | Passed |
| Missing required parameters | 422 | Passed |
| Structured logging verification | N/A | Passed |

All required validation scenarios returned meaningful error responses without crashing the API.

ERROR-level logging and unexpected exception handling are implemented but were not intentionally triggered during testing.

## 9. Sample Processing Statistics

| Metric | Result |
|--------|--------|
| Total Frames | 288 |
| Processed Frames | 285 |
| Total Detections | 285 |
| Average FPS | 7.27 |
| Processing Time | 39.2 seconds |
| Confidence Threshold | 0.25 |

A difference of three frames was observed between the reported video frame count and the number of successfully decoded frames.

## 10. Project Structure

```text
Day-13/
│
├── app/
│   ├── main.py
│   ├── exceptions.py
│   ├── routes/
│   │   └── video.py
│   ├── services/
│   │   ├── detector.py
│   │   └── video_processor.py
│   └── utils/
│       ├── file_utils.py
│       └── logger.py
│
├── models/
│   └── yolo11n.pt
├── uploads/
├── outputs/
├── logs/
│   └── app.log
├── screenshots/
├── requirements.txt
└── README.md
```

## 11. Installation and Execution

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI application:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

Health Check:

http://127.0.0.1:8000/health

## 12. Screenshots and Logs

- API testing screenshots are available in the `screenshots/` folder.
- Sample application logs are available in `logs/app.log`.
- Uploaded videos are stored in `uploads/`.
- Processed videos are stored in `outputs/`.

## 13. Learning Outcomes

- Implemented API input validation using FastAPI and Pydantic.
- Developed centralized exception handling.
- Created standardized JSON error responses.
- Implemented structured and rotating file logging.
- Integrated unique Request IDs and Job IDs.
- Logged AI inference statistics and processing performance.
- Tested invalid requests and verified HTTP status codes.
- Improved API reliability, maintainability, and debugging capabilities.

## Conclusion

Successfully upgraded the Day-12 AI Video Processing API into a more reliable, production-oriented backend service with validation, exception handling, structured logging, and health monitoring.

The current implementation uses in-memory job storage and FastAPI background tasks. Persistent job storage and dedicated task queues would be useful improvements for a larger production deployment.
