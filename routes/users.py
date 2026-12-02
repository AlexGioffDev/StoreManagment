from fastapi import APIRouter, Depends, HTTPException, status

from config.dependencies import CurrentUser, DbSession, require_roles
from entity.schema import UserResponse, UserRoleUpdate
from entity.user_entity import User
from entity.user_role import Role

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


@router.patch(
    "/{user_id}/role",
    response_model=UserResponse,
    dependencies=[Depends(require_roles(Role.ADMIN))],
)
def change_role(user_id: int, data: UserRoleUpdate, db: DbSession):
    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    user.role = data.role
    db.commit()
    db.refresh(user)

    return user
