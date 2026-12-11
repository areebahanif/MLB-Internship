# Day-14: Database Integration with FastAPI

## Mini Project: AI Processing History API

This project extends the Day-13 AI Video Processing API by integrating a SQLite database using SQLAlchemy. Instead of storing job information temporarily in memory, the application now permanently stores video processing history and results.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- YOLO11n
- OpenCV
- Pydantic
- Uvicorn

## Coding Practice

Practiced SQL and database fundamentals using `sql_practice.py` and `practice.db`.

The practice covered:

- Creating database tables and primary keys.
- Creating, reading, updating, and deleting records.
- Searching records by Job ID.
- Executing basic SQL queries.

## Database Structure

The application uses `jobs.db` to store video processing information in a table named `jobs`.

| Column | Data Type | Description |
|---|---|---|
| job_id | String | Unique primary key |
| filename | String | Uploaded video filename |
| status | String | Current processing status |
| created_at | DateTime | Job creation time |
| completed_at | DateTime | Job completion time |
| processing_time | Float | Processing duration in seconds |
| total_detections | Integer | Total objects detected across processed frames |
| output_file | String | Processed video path |

## Role of SQLAlchemy

SQLAlchemy is a Python ORM that allows the application to communicate with the database using Python classes and functions instead of manually writing SQL queries.

It manages database connections, models, sessions, and CRUD operations.

## Application Workflow

Upload Video → Create Job → Store in Database → Process Video → Update Status → Store Results

When a video is uploaded, the API generates a unique Job ID and creates a database record. YOLO processes the video in the background, while the application updates the job status and saves the processing results.

Users can retrieve previous jobs, search by Job ID, filter by status, and delete job records.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Application health check |
| POST | `/video/process` | Upload and process a video |
| GET | `/video/status/{job_id}` | Check processing status |
| GET | `/video/result/{job_id}` | Download processed video |
| GET | `/jobs` | Retrieve all job records |
| GET | `/jobs/{job_id}` | Retrieve a specific job |
| DELETE | `/jobs/{job_id}` | Delete a job record |
| GET | `/jobs?status=completed` | Filter completed jobs |

## CRUD Operations

- **Create:** Save a new video processing job.
- **Read:** Retrieve stored processing history.
- **Update:** Save processing status and results.
- **Delete:** Remove a job record.
- **Search:** Find a specific record using its Job ID.

## Example API Requests and Responses

### 1. Create a Processing Job

**POST /video/process**

Upload a video with a confidence threshold of 0.25.

Example response (202 Accepted):

```json
{
    "success": true,
    "request_id": "req_example",
    "job_id": "example_job_id",
    "confidence": 0.25,
    "status": "pending",
    "message": "Dear user, your video has been uploaded successfully. Your processing job has been created."
}
```

### 2. Retrieve a Job Record

**GET /jobs/2b68d59418434aa595e6e6bbf3e7425e**

Example response (200 OK):

```json
{
    "job_id": "2b68d59418434aa595e6e6bbf3e7425e",
    "filename": "9aed457ca6794683afb423bae74eb8b0.mp4",
    "status": "completed",
    "created_at": "2026-12-11T11:30:32.279823",
    "completed_at": "2026-12-11T11:30:56.666381",
    "processing_time": 24.357,
    "total_detections": 2126,
    "output_file": "outputs/2b68d59418434aa595e6e6bbf3e7425e_processed.mp4"
}
```

The output path is shortened for documentation.

### 3. Filter Completed Jobs — Challenge

**GET /jobs?status=completed**

Returns only jobs with completed processing status.

Supported statuses:

- pending
- processing
- completed
- failed

### 4. Delete a Job

**DELETE /jobs/{job_id}**

Example response (200 OK):

```json
{
    "success": true,
    "job_id": "example_job_id",
    "message": "Dear user, your job record has been deleted successfully.",
    "request_id": "req_example"
}
```

### 5. Unsupported File Validation

Example response (415 Unsupported Media Type):

```json
{
    "success": false,
    "error": "Dear user, this file format is not supported. Please upload a video in MP4, AVI, MOV, or MKV format.",
    "request_id": "req_example"
}
```

## Validation, Error Handling, and Logging

- Supported video formats: MP4, AVI, MOV, and MKV.
- Maximum file size: 100 MB.
- Confidence threshold: 0.0 to 1.0.
- User-friendly error messages.
- Appropriate HTTP status codes.
- Unique Request IDs and Job IDs.
- Structured logging with automatic log rotation.
- Database exception handling.
- Processing time and inference statistics logging.

## Testing Results

The application was tested using Swagger UI and SQLite database queries.

| Video | Status | Processing Time | Total Detections |
|---|---|---|---|
| Video 1 | Completed | 24.357 seconds | 2126 |
| Video 2 | Completed | 43.941 seconds | 1430 |
| Video 3 | Completed | 41.278 seconds | 1005 |

Database records remain available after restarting the application.

API testing and database screenshots are available in the `screenshots/` folder.

## Installation and Usage

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI application:

```bash
python -m uvicorn app.main:app --reload
```

The SQLite database and required tables are automatically created if they do not exist.

## Project Links

- **Local Swagger UI:** http://127.0.0.1:8000/docs
- **Public FastAPI Docs URL:** https://asthma-everyday-after-greene.trycloudflare.com/docs
- **GitHub Repository:** https://github.com/areebahanif/MLB-Internship/tree/main/Day-14

## Conclusion

The AI backend successfully integrates FastAPI, YOLO, SQLite, and SQLAlchemy to maintain permanent video processing history. All required CRUD operations, job history endpoints, status filtering, validation, error handling, and logging are implemented. 
