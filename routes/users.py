from fastapi import APIRouter

from config.dependencies import CurrentUser
from entity.schema import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(
    current_user: CurrentUser,
):
    return current_user


@router.get("/private")
def private_route(
    current_user: CurrentUser,
):
    return {
        "message": "Accesso consentito",
        "user_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }
