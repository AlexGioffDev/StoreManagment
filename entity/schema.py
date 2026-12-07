from pydantic import BaseModel, ConfigDict, EmailStr, Field

from entity.types import CustomDateTime, MovementType
from entity.user_role import Role


class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: Role

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserRoleUpdate(BaseModel):
    role: Role


class ProductCreate(BaseModel):
    name: str
    
    

class ProductResponse(BaseModel):
    product_id: int
    name: str
    available: bool
    quantity: int
    last_update: CustomDateTime

    model_config = ConfigDict(from_attributes=True)


class StockMovementCreate(BaseModel):
    movement_type: MovementType
    quantity: int = Field(gt=0)
    

class StockMovementResponse(BaseModel):
    movement_id: int
    product_id: int
    movement_type: MovementType
    quantity: int
    quantity_after: int
    created_at: CustomDateTime

    model_config = ConfigDict(from_attributes=True)


class MovementItem(BaseModel):
    movement_type: MovementType
    quantity: int
    quantity_after: int
    created_at: CustomDateTime

    model_config = ConfigDict(from_attributes=True)


class ProductDetailResponse(BaseModel):
    product_id: int
    name: str
    quantity: int
    available: bool
    movements: list[MovementItem]

    model_config = ConfigDict(from_attributes=True)
