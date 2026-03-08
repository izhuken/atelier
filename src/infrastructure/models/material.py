from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ._base import BaseModel


class Material(BaseModel):
    __tablename__ = "material"

    name: Mapped[str] = mapped_column(nullable=False, unique=True)

    metric_id: Mapped[UUID] = mapped_column(
        ForeignKey("material_metric.id", ondelete="RESTRICT"), nullable=False
    )

    metric: Mapped["MaterialMetric"] = relationship(backref="materials")
