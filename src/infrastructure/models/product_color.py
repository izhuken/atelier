from sqlalchemy.orm import Mapped, mapped_column

from ._base import BaseModel


class ProductColor(BaseModel):
    __tablename__ = "product_color"

    value: Mapped[str] = mapped_column(nullable=False, unique=True)
