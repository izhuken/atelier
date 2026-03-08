from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.fields import EncryptedString

from ._base import BaseModel


class Warehouse(BaseModel):
    __tablename__ = "warehouse"

    name: Mapped[str] = mapped_column(EncryptedString, nullable=False, unique=True)
    address: Mapped[str] = mapped_column(EncryptedString, nullable=False, unique=True)
