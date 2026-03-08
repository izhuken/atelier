from copy import deepcopy
from uuid import UUID

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel
from .stored_type import StoredType


class InvoiceItem(BaseModel):
    __tablename__ = "invoice_item"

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
    invoice_id: Mapped[UUID] = mapped_column(
        ForeignKey("invoice.id", ondelete="CASCADE"), nullable=False
    )

    product: Mapped["Product"] = relationship(backref="invoice_items")
    material: Mapped["Material"] = relationship(backref="invoice_items")

    def to_dict(self) -> dict:
        dict_data = super().to_dict()

        if self.stored_type == StoredType.PRODUCT:
            dict_data["item"] = deepcopy(self.product.to_dict())
        elif self.stored_type == StoredType.MATERIAL:
            dict_data["item"] = deepcopy(self.material.to_dict())

        return dict_data
