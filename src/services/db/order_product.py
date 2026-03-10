from uuid import UUID

from src.infrastructure.models import OrderMaterial
from src.repository import OrderProductRepository
from src.repository.dto import Paginated

from ._base_service import BaseService


class OrderProductService(BaseService):
    _repository: OrderProductRepository = OrderProductRepository()

    async def fetch_materials(
        self,
        order_id: UUID,
        page: int = 0,
        records_per_page: int = 50,
        **kwargs,
    ) -> Paginated[OrderMaterial]:
        return await self._repository.fetch_materials(
            order_id, page=page, records_per_page=records_per_page, **kwargs
        )
