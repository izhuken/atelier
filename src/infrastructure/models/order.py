from uuid import UUID

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel
from .order_status import OrderStatus


class Order(BaseModel):
    __tablename__ = "order"

    id: Mapped[int] = mapped_column(primary_key=True, unique=True, autoincrement=True)
    status: Mapped[OrderStatus] = mapped_column(
        Enum(OrderStatus), nullable=False, default=OrderStatus.BACKLOG
    )

    client_id: Mapped[UUID] = mapped_column(
        ForeignKey("client.id", ondelete="RESTRICT"), nullable=True
    )
    contractor_id: Mapped[UUID] = mapped_column(
        ForeignKey("contractor.id", ondelete="RESTRICT"), nullable=True
    )
    company_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )
    contractor_warehouse_id: Mapped[UUID] = mapped_column(
        ForeignKey("warehouse.id", ondelete="RESTRICT"), nullable=True, default=None
    )

    client: Mapped["Client"] = relationship(backref="orders")
    contractor: Mapped["Contractor"] = relationship(backref="orders")
    contractor_warehouse: Mapped["Warehouse"] = relationship(
        backref="contractor_orders", foreign_keys=[contractor_warehouse_id]
    )
