
from pydantic import (
    BaseModel,
    EmailStr,
    ConfigDict,
    Field
)
from typing import Optional, Literal
from datetime import datetime


# User Registration
class UserRegister(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )


# User Login
class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=1,
        max_length=128
    )


# User Profile Response
class UserResponse(BaseModel):

    id: int
    username: str
    email: EmailStr
    role: Literal["user", "admin"]
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# JWT Token Response
class TokenResponse(BaseModel):

    access_token: str

    token_type: str = "bearer"


# Video Processing Job Response
class JobResponse(BaseModel):

    id: int
    user_id: int
    filename: str

    status: Literal[
        "pending",
        "processing",
        "completed",
        "failed"
    ]

    result: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
