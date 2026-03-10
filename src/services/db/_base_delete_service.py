from typing import TypeVar
from uuid import UUID

from src.repository.impl import BaseSQLAlchemyRepository

from .converter import to_uuid

T = TypeVar("T")


class BaseDeleteService:
    _repository: BaseSQLAlchemyRepository

    async def delete(self, id: int | UUID) -> None:
        return await self._repository.delete(id=to_uuid(id))
