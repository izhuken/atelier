from typing import TypeVar

from src.repository.impl import BaseSQLAlchemyRepository

T = TypeVar("T")


class BaseCreateService:
    _repository: BaseSQLAlchemyRepository

    async def create(self, payload: dict, **kwargs) -> T:
        return await self._repository.create(payload)
