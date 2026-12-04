# Day-08: Student Management REST API

## Project Overview

This project is a simple Student Management REST API developed using **Python and FastAPI**.

It allows users to add, view, search, update, and delete student records. The application uses an in-memory dictionary for temporary data storage instead of a database.

## 1. What is a REST API?

REST stands for Representational State Transfer.

A REST API allows different applications to communicate with each other over HTTP.

It uses HTTP methods such as:
- GET – Retrieve data.
- POST – Create new data.
- PUT – Update existing data.
- DELETE – Remove data.

In this project, the REST API manages student information through different endpoints.

## 2. Difference Between GET and POST

**GET Method**

- Used to retrieve information from the server.
- Does not create a new student.
- Can return all students or a specific student.

Example:
`GET /students/`

**POST Method**

- Used to send new information to the server.
- Creates a new student record.
- Accepts data in JSON format.

Example:
`POST /students/`

## 3. What is Pydantic?

Pydantic is a Python library used for data validation and data management.

In FastAPI, Pydantic helps to:
- Validate incoming request data.
- Check data types.
- Ensure required fields are provided.
- Validate email formats.
- Reject invalid values.

For example, the API rejects a negative student age and an invalid email address.

## 4. Project Structure

```text
Day-08/
│
├── app/
│   ├── main.py
│   │
│   ├── routes/
│   │   └── students.py
│   │
│   └── schemas/
│       └── student.py
│
├── Screenshots/
│   ├── Swagger/
│   └── Thunder/
│
├── requirements.txt
├── README.md
└── .gitignore
```

**File Description:**

- `main.py` – Creates the FastAPI application and registers routes.
- `students.py` – Contains student API endpoints and CRUD operations.
- `student.py` – Contains Pydantic schemas for student data validation.
- `requirements.txt` – Contains project dependencies.
- `Screenshots/` – Contains API testing screenshots.
- `.gitignore` – Prevents unnecessary files from being tracked by Git.

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health check |
| GET | `/students/` | View all students |
| POST | `/students/` | Add a new student |
| GET | `/students/{student_id}` | Search student by ID |
| GET | `/students/?search=Ahmed` | Search student by name |
| PUT | `/students/{student_id}` | Update student information |
| DELETE | `/students/{student_id}` | Delete a student |

## 6. API Request and Response Examples

### A. POST – Add Student

Request:

```json
{
  "name": "Ahmed Khan",
  "age": 24,
  "email": "ahmed@gmail.com",
  "course": "Machine Learning"
}
```

Response:

```json
{
  "id": 1,
  "name": "Ahmed Khan",
  "age": 24,
  "email": "ahmed@gmail.com",
  "course": "Machine Learning"
}
```

Status Code: `201 Created`

### B. GET – View All Students

Request:

`GET /students/`

Response:

```json
[
  {
    "id": 1,
    "name": "Ahmed Khan",
    "age": 24,
    "email": "ahmed@gmail.com",
    "course": "Machine Learning"
  }
]
```

Status Code: `200 OK`

### C. GET – Search Student by ID

Request:

`GET /students/1`

Response:

```json
{
  "id": 1,
  "name": "Ahmed Khan",
  "age": 24,
  "email": "ahmed@gmail.com",
  "course": "Machine Learning"
}
```

### D. PUT – Update Student

Request:

`PUT /students/1`

Body:

```json
{
  "name": "Ahmed Khan Updated",
  "age": 25
}
```

Response: Updated student information.

Status Code: `200 OK`

### E. DELETE – Delete Student

Request:

`DELETE /students/1`

Response:

```json
{
  "message": "Student deleted successfully"
}
```

## 7. Error Handling and Validation

The API handles different errors:

- `400 Bad Request` – Duplicate email or empty update request.
- `404 Not Found` – Student does not exist.
- `422 Unprocessable Entity` – Invalid request data.

Example:

If a user enters a negative age, Pydantic validation rejects the request.

## 8. Installation and Setup

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python -m uvicorn app.main:app --reload
```

### Step 5: Open Swagger UI

Visit:

`http://127.0.0.1:8000/docs`

Swagger UI allows users to view and test all API endpoints.

## 9. API Testing Tools

The application was tested using:

1. **Swagger UI** – For testing API endpoints and viewing request and response data.
2. **Thunder Client** – For sending HTTP requests and checking API responses directly inside Visual Studio Code.

Screenshots of both testing tools are included in the Screenshots folder.

## 10. Data Storage

This project uses an in-memory Python dictionary to store student records.

No database is connected at this stage.

**Note:** Student records are temporary and are lost when the application restarts.

## Conclusion

The Student Management REST API demonstrates the basic concepts of FastAPI, REST architecture, HTTP methods, Pydantic validation, CRUD operations, and API testing.

This project provides a foundation for developing more advanced APIs with database integration in future projects.
