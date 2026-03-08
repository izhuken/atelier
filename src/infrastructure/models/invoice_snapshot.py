from typing import Any
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from ._base import BaseModel


class InvoiceSnapshot(BaseModel):
    __tablename__ = "invoice_snapshot"

    items: Mapped[list[Any]] = mapped_column(default=[], nullable=False)

    invoice_id: Mapped[UUID] = mapped_column(
        ForeignKey("invoice.id", ondelete="CASCADE"), nullable=True, default=None
    )
    sender_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )
    recipient_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )
