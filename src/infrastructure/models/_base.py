from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database import Base


class BaseModel(Base):
    __abstract__ = True

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4, unique=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    def to_dict(self):
        result = {}

        model_values = self.__dict__
        model_values.pop("_sa_instance_state", None)

        for field in model_values:
            column = getattr(self, field)

            if isinstance(column, BaseModel):
                column = column.to_dict()

            if isinstance(column, UUID):
                column = str(column)

            if isinstance(column, datetime):
                column = column.isoformat()

            result[field] = column
        return result
