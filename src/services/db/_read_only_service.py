from typing import TypeVar
from uuid import UUID

from src.repository.dto import Paginated
from src.repository.impl import BaseSQLAlchemyRepository

from .converter import to_uuid

T = TypeVar("T")


class BaseReadOnlyService:
    _repository: BaseSQLAlchemyRepository

    async def get_all(
        self,
        page: int = 0,
        records_per_page: int = 50,
        order_by: str | None = "-created_at",
        *args,
        **kwargs,
    ) -> Paginated[T]:
        return await self._repository.get_all(
            page=page, records_per_page=records_per_page, order_by=order_by, **kwargs
        )

    async def get_by_id(self, id: str | UUID) -> T:
        return await self._repository.get_by_condition(id=to_uuid(id))
