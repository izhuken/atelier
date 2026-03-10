from hashlib import sha256
from uuid import UUID

from src.infrastructure.models import User, UserStatus
from src.repository import UserRepository
from src.services.exc import ProcessingError

from ._base_delete_service import BaseDeleteService
from ._read_only_service import BaseReadOnlyService
from .converter import to_uuid


class UserService(BaseReadOnlyService, BaseDeleteService):
    def __init__(self):
        self._repository = UserRepository()

    async def add_user(self, username: str, password: str) -> bool:
        return await self._repository.create(
            {
                "username": username,
                "password": self.__get_password_hash(password),
                "status": UserStatus.INACTIVE,
            }
        )

    async def update_username(self, id: UUID, new_username: str):
        return await self._repository.update(to_uuid(id), {"username": new_username})

    async def change_password(self, id: UUID, new_password: str):
        return await self._repository.update(
            to_uuid(id), {"password": self.__get_password_hash(new_password)}
        )

    async def authenticate(self, password: str) -> User:
        user = await self.fetch_current()

        if user.password != self.__get_password_hash(password):
            raise ProcessingError("Ошибка! Пароли не совпадают!")

        return user

    async def fetch_current(self) -> User:
        return await self._repository.get_by_condition(status=UserStatus.ACTIVE)

    def __get_password_hash(self, password: str) -> str:
        hash_object = sha256(password.encode())
        return hash_object.hexdigest()
