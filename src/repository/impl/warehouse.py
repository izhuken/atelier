from src.infrastructure.models import Warehouse

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class WarehouseRepository(BaseSQLAlchemyRepository):
    model = Warehouse
