from math import ceil
from typing import Any
from uuid import UUID

from sqlalchemy import func, select

from src.infrastructure.models import (
    Material,
    MaterialMetric,
    OrderMaterial,
    OrderProduct,
    ProductRates,
)
from src.repository.dto import Paginated

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class OrderProductRepository(BaseSQLAlchemyRepository):
    model = OrderProduct
    additional_tables = ["product"]

    async def fetch_materials(
        self,
        order_id: UUID,
        page: int = 0,
        records_per_page: int = 50,
        **kwargs: dict[str, Any],
    ):
        query = (
            select(
                Material.id,
                Material.name,
                MaterialMetric.name.label("metric_name"),
                func.sum(ProductRates.quantity * OrderProduct.quantity).label(
                    "total_quantity"
                ),
                OrderProduct.created_at,
                OrderProduct.updated_at,
            )
            .select_from(OrderProduct)
            .filter(OrderProduct.order_id == order_id)
            .outerjoin(OrderProduct.product)
            .outerjoin(
                ProductRates, (ProductRates.product_id == OrderProduct.product_id)
            )
            .outerjoin(ProductRates.material)
            .outerjoin(Material.metric)
            .group_by(Material.name)
            .offset((page - 1) * records_per_page)
            .limit(records_per_page)
        )

        count_query = (
            select(func.count(OrderProduct.id))
            .select_from(OrderProduct)
            .outerjoin(OrderProduct.product)
            .outerjoin(
                ProductRates, (ProductRates.product_id == OrderProduct.product_id)
            )
            .outerjoin(ProductRates.material)
            .group_by(Material.name)
        )

        async with self._session() as session:
            entities = (await session.execute(query)).all()
            total_count = (await session.execute(count_query)).scalar()

            total_pages = ceil(total_count / records_per_page)

            return Paginated(
                data=list(map(lambda x: OrderMaterial(**x._asdict()), entities)),
                current_page=page,
                total_pages=total_pages,
                records_count=total_count,
                has_next=(page + 1) < total_pages,
                has_previous=page != 0,
            )
