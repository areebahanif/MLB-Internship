
from fastapi import APIRouter, HTTPException, status
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse

router = APIRouter()

# Temporary in-memory storage
students = {}

next_id = 1


# 1. GET: View all students and search by name
@router.get("/", response_model=list[StudentResponse])
def get_students(search: str = None):

    result = list(students.values())

    if search:
        result = [
            student for student in result
            if search.lower() in student["name"].lower()
        ]

    return result


# 2. POST: Add a new student
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(student: StudentCreate):

    global next_id

    # Check duplicate email
    for existing in students.values():
        if existing["email"] == str(student.email):
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    new_student = {
        "id": next_id,
        **student.model_dump()
    }

    students[next_id] = new_student
    next_id += 1

    return new_student


# 3. GET: Search student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# 4. PUT: Update student information
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentUpdate):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_data = student.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No information provided for update"
        )

    # Check duplicate email during update
    if "email" in update_data:
        for existing_id, existing in students.items():

            if (
                existing_id != student_id
                and existing["email"] == str(update_data["email"])
            ):
                raise HTTPException(
                    status_code=400,
                    detail="Email already exists"
                )

    students[student_id].update(update_data)

    return students[student_id]


# 5. DELETE: Delete student
@router.delete("/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    return {
        "message": "Student deleted successfully"
    }
