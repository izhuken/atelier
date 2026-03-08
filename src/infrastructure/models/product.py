from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel


class Product(BaseModel):
    __tablename__ = "product"

    name: Mapped[str] = mapped_column(nullable=False, unique=False)

    size_id: Mapped[UUID] = mapped_column(
        ForeignKey("product_size.id", ondelete="RESTRICT"), nullable=True, default=None
    )
    color_id: Mapped[UUID] = mapped_column(
        ForeignKey("product_color.id", ondelete="RESTRICT"), nullable=True, default=None
    )

    size: Mapped["ProductSize"] = relationship(backref="products")
    color: Mapped["ProductColor"] = relationship(backref="products")
