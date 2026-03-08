from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel


class ProductRates(BaseModel):
    __tablename__ = "product_rates"

    quantity: Mapped[float] = mapped_column(nullable=False)

    material_id: Mapped[UUID] = mapped_column(
        ForeignKey("material.id", ondelete="RESTRICT")
    )
    product_id: Mapped[UUID] = mapped_column(
        ForeignKey("product.id", ondelete="CASCADE")
    )

    material: Mapped["Material"] = relationship(backref="product_rates")
