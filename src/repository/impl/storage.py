from math import ceil
from typing import Any
from uuid import UUID

from sqlalchemy import and_, func, or_, select
from sqlalchemy.exc import DBAPIError, IntegrityError

from src.infrastructure.models import BaseModel, Storage, StoredType
from src.repository.dto.paginated import Paginated
from src.repository.exc import UpdateError

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class StorageRepository(BaseSQLAlchemyRepository):
    model = Storage
    additional_tables = ["product", "material"]

    async def get_all(
        self,
        page: int = 0,
        records_per_page: int = 50,
        order_by: str | None = None,
        positive: bool = False,
        **kwargs: dict[str, Any],
    ) -> Paginated[BaseModel]:
        statement = select(self.model)
        count_statement = select(func.count(self.model.id)).select_from(self.model)
        statement = self._set_additional_tables(statement)
        statement = (
            statement.filter(
                *[getattr(self.model, key) == value for key, value in kwargs.items()]
            )
            .select_from(self.model)
            .offset((page - 1) * records_per_page)
            .limit(records_per_page)
        )

        statement = self._ordering_statement(statement, order_by)

        if positive:
            statement = statement.filter(self.model.quantity > 0)
            count_statement = count_statement.filter(self.model.quantity > 0)

        async with self._session() as session:
            entities = (await session.execute(statement)).scalars().unique().all()
            total_count = (await session.execute(count_statement)).scalar()

            total_pages = ceil(total_count / records_per_page)

            return Paginated(
                data=entities,
                current_page=page,
                total_pages=total_pages,
                records_count=total_count,
                has_next=(page + 1) < total_pages,
                has_previous=page != 0,
            )

    async def bulk_quantity_update(
        self, warehouse_id: UUID, incoming_items: list[Storage]
    ):
        try:
            async with self._session() as session:
                for item in incoming_items:
                    statement = select(self.model).filter(
                        and_(
                            self.model.warehouse_id == warehouse_id,
                            or_(
                                self.model.material_id == item.id,
                                self.model.product_id == item.id,
                            ),
                        )
                    )
                    item_from_db: Storage | None = (
                        await session.execute(statement)
                    ).scalar()

                    if item_from_db is None:
                        statement = self.model(
                            warehouse_id=warehouse_id,
                            quantity=item.quantity,
                            stored_type=item.stored_type,
                        )

                        if item.stored_type == StoredType.MATERIAL:
                            statement.material_id = item.id
                        else:
                            statement.product_id = item.id

                        session.add(statement)
                    else:
                        item_from_db.quantity = item.quantity
                        session.add(item_from_db)
                await session.commit()
            return True
        except IntegrityError, DBAPIError:
            raise UpdateError("Ошибка создания объекта!")
