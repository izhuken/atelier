from uuid import UUID

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel
from .stored_type import StoredType


class Storage(BaseModel):
    __tablename__ = "storage"

    stored_type: Mapped[StoredType] = mapped_column(
        Enum(StoredType), nullable=False, default=StoredType.MATERIAL
    )
    quantity: Mapped[float] = mapped_column(nullable=False, default=0.0)

    material_id: Mapped[UUID] = mapped_column(
        ForeignKey("material.id", ondelete="RESTRICT"), nullable=True
    )
    product_id: Mapped[UUID] = mapped_column(
        ForeignKey("product.id", ondelete="RESTRICT"), nullable=True
    )
    warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="CASCADE"), nullable=False
    )

    material: Mapped["Material"] = relationship(backref="storage")
    product: Mapped["Product"] = relationship(backref="storage")
