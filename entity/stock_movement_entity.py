from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from config.database import Base
from entity.types import MovementType

if TYPE_CHECKING:
    from entity.product_entity import Product


class StockMovement(Base):
    __tablename__ = "stock_movements"
    __table_args__ = (CheckConstraint(
        "quantity > 0", name="ck_movement_quantity_positivity"
    ),)

    movement_id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.product_id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )

    movement_type: Mapped[MovementType] = mapped_column(
        Enum(
            MovementType,
            values_callable=lambda e: [m.value for m in e],
            native_enum=False,
        ),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(nullable=False)

    quantity_after: Mapped[int] = mapped_column(nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), index=True, nullable=False
    )

    product: Mapped[Product] = relationship(back_populates="movements")
