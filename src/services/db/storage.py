from uuid import UUID

from src.infrastructure.models import Storage, StoredType
from src.repository import StorageRepository
from src.repository.dto import Paginated

from ._read_only_service import BaseReadOnlyService
from .converter import to_uuid


class StorageService(BaseReadOnlyService):
    def __init__(self):
        self._repository = StorageRepository()

    async def fetch_materials(
        self,
        warehouse_id: UUID | str,
        page: int = 0,
        records_per_page: int = 50,
        order_by: str | None = "-created_at",
        positive: bool = False,
    ) -> Paginated[Storage]:
        return await self._repository.get_all(
            page=page,
            records_per_page=records_per_page,
            order_by=order_by,
            positive=positive,
            stored_type=StoredType.MATERIAL,
            warehouse_id=to_uuid(warehouse_id),
        )

    async def fetch_products(
        self,
        warehouse_id: UUID | str,
        page: int = 0,
        records_per_page: int = 50,
        order_by: str | None = "-created_at",
        positive: bool = False,
    ) -> Paginated[Storage]:
        return await self._repository.get_all(
            page=page,
            records_per_page=records_per_page,
            order_by=order_by,
            positive=positive,
            stored_type=StoredType.PRODUCT,
            warehouse_id=to_uuid(warehouse_id),
        )
