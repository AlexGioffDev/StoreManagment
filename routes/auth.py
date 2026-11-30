from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from config.security import create_access_token, hash_password, verify_password
from entity.schema import TokenResponse, UserLogin, UserRegister, UserResponse
from entity.user_entity import User

router = APIRouter(prefix="/auth", tags=["Authentication"])

from config.dependencies import DbSession


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def register(data: UserRegister, db: DbSession):
    email = data.email.lower()

    existing_user = db.scalar(select(User).where(User.email == email))

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Email already used"
        )

    user = User(
        email=email, hashed_password=hash_password(data.password), role="viewer"
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.post("/login", response_model=TokenResponse)
def login(data: UserLogin, db: DbSession):
    email = data.email.lower()

    user = db.scalar(select(User).where(User.email == email))

    if user is None or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email or password not valid",
        )

    access_token = create_access_token(user.id)

    return {"access_token": access_token, "token_type": "Bearer"}
