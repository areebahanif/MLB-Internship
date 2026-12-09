# Day 12 – Video Processing with FastAPI

## Mini Project: AI Video Processing API

## Project Overview

An AI Video Processing API developed using FastAPI, YOLO11n, and OpenCV. The API allows users to upload videos, perform object detection in the background, track processing progress, and download processed videos.

## Technologies Used

- Python
- FastAPI
- YOLO11n
- OpenCV
- Uvicorn
- Swagger UI
- Thunder Client

## Features

- Video upload and validation.
- Large file handling using 1 MB chunks with a 100 MB upload limit.
- Frame-by-frame object detection.
- Bounding boxes, class names, confidence scores, and frame numbers.
- Background processing and unique Job IDs.
- Processing status and progress tracking.
- Processed video downloading.
- Processing statistics and error handling.

## Project Structure

```text
Day-12/
├── app/
│   ├── main.py
│   ├── routes/
│   │   └── video.py
│   ├── services/
│   │   ├── detector.py
│   │   └── video_processor.py
│   └── utils/
│       └── file_utils.py
├── models/
│   └── yolo11n.pt
├── uploads/
├── outputs/
├── screenshots/
├── requirements.txt
└── README.md
```

## How Video Processing Works

OpenCV reads the uploaded video frame by frame. Each frame is passed to YOLO11n for object detection. Bounding boxes, class names, confidence scores, and frame numbers are displayed. The processed frames are combined and saved as a new MP4 video.

## Background Processing

Video processing is a time-consuming task. FastAPI BackgroundTasks allows the API to return a Job ID before processing finishes. Users can check the processing status and download the result after completion without keeping the original request waiting.

## Job Workflow

Client → Upload Video → Validation → Job ID → Background Processing → YOLO Detection → Completed → Download Result

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health check |
| POST | `/video/process` | Upload and process video |
| GET | `/video/status/{job_id}` | Check status and statistics |
| GET | `/video/result/{job_id}` | Download processed video |

## Installation and Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI application:

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## Testing Results

The API was tested using Swagger UI and Thunder Client.

| Test Video | Description | Result |
|---|---|---|
| Short Video | Single person walking | Successful |
| Long Video | Road traffic with vehicles and people | Successful |
| Multiple Objects | Multiple-object detection | Successful |

## Processing Performance

Short video testing results:

| Metric | Result |
|---|---|
| Total Reported Frames | 288 |
| Processed Frames | 285 |
| Total Detections | 285 |
| Average Processing FPS | 4.02 |
| Processing Time | 70.93 seconds |
| Progress | 100% |
| Status | Completed |

Processing performance depends on video duration, resolution, and available hardware.

## Error Handling

| Error | HTTP Status Code |
|---|---|
| Empty video | 400 |
| Invalid Job ID | 404 |
| Result requested before completion | 409 |
| File size exceeds limit | 413 |
| Invalid file type | 415 |
| Unsupported video format | 415 |
| Missing file | 422 |
| Corrupted video | 422 |
| Processing failure | 500 |

Processing failure handling was implemented, but controlled failure testing was not fully verified.

## Challenges and Solutions

| Challenge | Solution |
|---|---|
| Large video uploads | Implemented chunk-based file reading. |
| Long processing time | Used background tasks and a lightweight YOLO model. |
| Shared resource access | Implemented thread locks. |
| Uvicorn port conflicts | Used an alternative port. |
| Thunder Client binary response limitation | Verified video downloading through Swagger UI. |
| Incorrect object classifications | Analyzed detections and model limitations. |
| GitHub file size limit | Compressed large videos using OpenCV. |
| Insufficient storage | Used existing libraries instead of installing additional software. |

## Limitations

- Job information resets when the server restarts.
- Original video audio is not preserved.
- Some objects may be missed or incorrectly classified.
- Reported and processed frame counts may differ.
- Corrupted video validation is limited to initial video readability.

## Deliverables

- FastAPI project source code.
- YOLO video processing code.
- Requirements file.
- Three test videos.
- Processed output videos.
- API testing screenshots.
- Test results and documentation.

## Conclusion

This project demonstrates YOLO integration with FastAPI for video object detection, background processing, Job ID management, progress tracking, error handling, and processed video downloading.
