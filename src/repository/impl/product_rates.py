from src.infrastructure.models import ProductRates

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ProductRatesRepository(BaseSQLAlchemyRepository):
    model = ProductRates
    additional_tables = ["material"]
