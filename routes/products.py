from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from starlette.status import HTTP_409_CONFLICT

from config.dependencies import CurrentUser, DbSession, require_roles
from entity.product_entity import Product
from entity.schema import (
    ProductCreate,
    ProductDetailResponse,
    ProductResponse,
    StockMovementCreate,
    StockMovementResponse,
)
from entity.user_role import Role
from services.stock import register_movement

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/", response_model=list[ProductResponse])
def get_all(db: DbSession):
    query = select(Product)
    products = db.scalars(query).all()

    return products


@router.post(
    "/create",
    response_model=ProductResponse,
    dependencies=[Depends(require_roles(Role.ADMIN))],
    status_code=status.HTTP_201_CREATED,
)
def create(data: ProductCreate, db: DbSession):
    exist = db.scalar(select(Product).where(Product.name == data.name))

    if exist:
        raise HTTPException(
            status_code=HTTP_409_CONFLICT, detail="Product already exist"
        )

    product = Product(name=data.name)
    db.add(product)
    db.commit()
    db.refresh(product)

    return product


@router.post(
    "/{product_id}/movements",
    response_model=StockMovementResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(Role.ADMIN, Role.OPERATOR))],
)
def change_quantity(product_id: int, data: StockMovementCreate, db: DbSession):
    return register_movement(db, product_id, data.movement_type, data.quantity)


@router.get("/{product_id}/data", response_model=ProductDetailResponse)
def get_product_data(product_id: int, db: DbSession):
    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Product not found")

    return product
