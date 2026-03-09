from src.infrastructure.models import ProductColor

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ProductColorRepository(BaseSQLAlchemyRepository):
    model = ProductColor
