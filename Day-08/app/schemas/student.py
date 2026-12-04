
from pydantic import BaseModel, Field, EmailStr
from typing import Optional


# Model for creating a student
class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, le=100)
    email: EmailStr
    course: str = Field(min_length=2, max_length=50)


# Model for updating a student
class StudentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    age: Optional[int] = Field(default=None, gt=0, le=100)
    email: Optional[EmailStr] = None
    course: Optional[str] = Field(default=None, min_length=2, max_length=50)


# Model for API response
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    course: str
