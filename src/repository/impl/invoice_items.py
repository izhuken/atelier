from sqlalchemy import Select
from sqlalchemy.orm import selectinload

from src.infrastructure.models import InvoiceItem, Material, Product

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class InvoiceItemsRepository(BaseSQLAlchemyRepository):
    model = InvoiceItem
    additional_tables: list[str] | None = ["product", "material", "material__metric"]

    def _set_additional_tables(self, statement: Select) -> Select:
        statement = statement.options(
            selectinload(self.model.product).selectinload(Product.color)
        )
        statement = statement.options(
            selectinload(self.model.product).selectinload(Product.size)
        )
        statement = statement.options(
            selectinload(self.model.material).selectinload(Material.metric)
        )
        return statement
