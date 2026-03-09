from src.infrastructure.models import ProductSize

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ProductSizeRepository(BaseSQLAlchemyRepository):
    model = ProductSize
