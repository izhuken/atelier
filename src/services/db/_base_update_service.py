from typing import TypeVar
from uuid import UUID

from src.repository.impl import BaseSQLAlchemyRepository

from .converter import to_uuid

T = TypeVar("T")


class BaseUpdateService:
    _repository: BaseSQLAlchemyRepository

    async def update(self, id: int | UUID, data: dict) -> T:
        return await self._repository.update(to_uuid(id), data)
