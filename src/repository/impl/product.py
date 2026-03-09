from src.infrastructure.models import Product

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ProductRepository(BaseSQLAlchemyRepository):
    model = Product
    additional_tables = ["size", "color"]
