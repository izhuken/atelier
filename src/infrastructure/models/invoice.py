from datetime import datetime
from uuid import UUID

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from ._base import BaseModel
from .invoice_type import InvoiceType
from .stored_type import StoredType


class Invoice(BaseModel):
    __tablename__ = "invoice"

    id: Mapped[int] = mapped_column(primary_key=True, unique=True, autoincrement=True)
    sender_person: Mapped[str] = mapped_column(nullable=True)  # отправитель
    recipient_person: Mapped[str] = mapped_column(nullable=True)  # получатель
    invoice_type: Mapped[InvoiceType] = mapped_column(
        Enum(InvoiceType), nullable=False, default=InvoiceType.INCOMING
    )
    stored_type: Mapped[StoredType] = mapped_column(
        Enum(StoredType), nullable=False, default=StoredType.MATERIAL
    )
    is_approved: Mapped[bool] = mapped_column(default=False, nullable=False)
    approving_date: Mapped[datetime | None] = mapped_column(nullable=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("order.id", ondelete="SET NULL"), nullable=True
    )
    sender_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )
    recipient_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )
