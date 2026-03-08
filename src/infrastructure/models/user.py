from sqlalchemy import Enum
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.fields import EncryptedString

from ._base import BaseModel
from .user_status import UserStatus


class User(BaseModel):
    __tablename__ = "user"

    username: Mapped[str] = mapped_column(EncryptedString, nullable=False, unique=True)
    password: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[UserStatus] = mapped_column(
        Enum(UserStatus), nullable=False, default=UserStatus.INACTIVE
    )

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "username": self.username,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
