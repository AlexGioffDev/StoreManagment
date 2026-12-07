from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from entity.product_entity import Product
from entity.stock_movement_entity import StockMovement
from entity.types import MovementType


def register_movement(
    db: Session, product_id: int, movement_type: MovementType, quantity: int
) -> StockMovement:
    product = db.get(Product, product_id, with_for_update=True)

    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found")

    match movement_type:
        case MovementType.IN:
            new_quantity = product.quantity + quantity
            moved = quantity

        case MovementType.OUT:
            new_quantity = product.quantity - quantity

            if new_quantity < 0:
                raise HTTPException(
                    status.HTTP_409_CONFLICT, "Not enough products in stock"
                )
            moved = quantity

        case MovementType.ADJUSTMENT:
            new_quantity = quantity
            moved = abs(new_quantity - product.quantity)

            if moved == 0:
                raise HTTPException(
                    status.HTTP_409_CONFLICT,
                    "Quantity is already correct for this product",
                )

    product.quantity = new_quantity
    product.available = new_quantity > 0

    movement = StockMovement(
        product_id=product_id,
        movement_type=movement_type,
        quantity=moved,
        quantity_after=new_quantity,
    )

    db.add(movement)
    db.commit()
    db.refresh(movement)

    return movement
