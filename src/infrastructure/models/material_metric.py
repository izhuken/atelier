from sqlalchemy.orm import Mapped, mapped_column

from ._base import BaseModel


class MaterialMetric(BaseModel):
    __tablename__ = "material_metric"

    name: Mapped[str] = mapped_column(nullable=False, unique=True)
    code: Mapped[str] = mapped_column(nullable=False, unique=True)
