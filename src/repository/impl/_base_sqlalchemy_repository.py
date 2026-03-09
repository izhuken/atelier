from math import ceil
from typing import Any
from uuid import UUID

from sqlalchemy import Select, Update, delete, func, select, update
from sqlalchemy.exc import DBAPIError, IntegrityError
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.orm import selectinload

from src.infrastructure.database import get_engine
from src.infrastructure.models import BaseModel
from src.repository.dto import Paginated
from src.repository.exc import CreateError, DeleteError, FetchError, UpdateError


class BaseSQLAlchemyRepository:
    model: BaseModel
    additional_tables: list[str] | None = []

    @property
    def _session(self):
        return async_sessionmaker(get_engine(), expire_on_commit=False)

    async def get_all(
        self,
        page: int = 0,
        records_per_page: int = 50,
        order_by: str | None = None,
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

    async def get_by_condition(self, **kwargs) -> BaseModel:
        statement = select(self.model)
        statement = self._set_additional_tables(statement)
        statement = statement.select_from(self.model).filter(
            *[getattr(self.model, key) == value for key, value in kwargs.items()]
        )

        async with self._session() as session:
            data = (await session.execute(statement)).scalar_one_or_none()

            if not data:
                raise FetchError("Запись не найдена!")

            return data

    async def create(self, payload: dict) -> BaseModel:
        new_entity = self.model(**payload)

        try:
            async with self._session() as session:
                session.add(new_entity)
                await session.commit()
                await session.refresh(new_entity)
                return new_entity
        except IntegrityError, DBAPIError:
            raise CreateError("Ошибка создания объекта!")

    async def update(self, id: UUID | int, payload: dict) -> BaseModel:
        statement = update(self.model)
        statement: Update = self._set_additional_tables(statement)
        statement = (
            statement.values(**payload).where(self.model.id == id).returning(self.model)
        )

        try:
            async with self._session() as session:
                entity = (await session.execute(statement)).unique().scalar()

                if entity is None:
                    raise UpdateError("Объект не найден!")

                await session.commit()
                await session.refresh(entity)

                return entity
        except IntegrityError, DBAPIError:
            raise UpdateError("Ошибка создания объекта!")

    async def delete(self, id: UUID | int) -> None:
        statement = delete(self.model).where(self.model.__table__.c.id == id)

        try:
            async with self._session() as session:
                (await session.execute(statement)).unique().scalar()
                await session.commit()
        except IntegrityError, DBAPIError:
            raise DeleteError(
                "Ошибка. Перед удалением записи убедитесь, что она не используется в других объектах."
            )

    def _ordering_statement(
        self, statement: Select, order_column: str | None = None
    ) -> Select:
        reverse = False

        if order_column is None:
            return statement

        if order_column.startswith("-"):
            reverse = True
            order_column = order_column[1:]

        if not hasattr(self.model, order_column):
            return statement

        attribute = getattr(self.model, order_column)
        return statement.order_by(attribute.desc() if reverse else attribute.asc())

    def _set_additional_tables(self, statement: Select) -> Select:
        for table in self.additional_tables:
            statement = statement.options(selectinload(getattr(self.model, table)))

        return statement
