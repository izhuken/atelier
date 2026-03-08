from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.fields import EncryptedString

from ._base import BaseModel


class Contractor(BaseModel):
    __tablename__ = "contractor"

    name: Mapped[str] = mapped_column(EncryptedString, nullable=False, unique=True)
    phone: Mapped[str] = mapped_column(EncryptedString, nullable=False)
    email: Mapped[str] = mapped_column(EncryptedString, nullable=True, default=None)
    address: Mapped[str] = mapped_column(EncryptedString, nullable=True, default=None)
