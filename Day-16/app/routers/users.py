from fastapi import APIRouter, Depends
from app.models import User
from app.schemas import UserResponse
from app.dependencies import get_current_user

router = APIRouter(tags=["Users"])


@router.get("/auth/me", response_model=UserResponse)
def get_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user