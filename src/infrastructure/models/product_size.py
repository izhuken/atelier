from sqlalchemy.orm import Mapped, mapped_column

from ._base import BaseModel


class ProductSize(BaseModel):
    __tablename__ = "product_size"

    value: Mapped[str] = mapped_column(nullable=False, unique=True)
    height: Mapped[str | None] = mapped_column(
        nullable=True, default=None, unique=False
    )
