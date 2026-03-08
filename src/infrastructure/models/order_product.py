from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel


class OrderProduct(BaseModel):
    __tablename__ = "order_product"

    quantity: Mapped[float] = mapped_column(nullable=False)

    order_id: Mapped[UUID] = mapped_column(ForeignKey("order.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"))

    product: Mapped["Product"] = relationship(backref="order_products")
