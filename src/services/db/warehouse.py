from src.repository import WarehouseRepository

from ._base_service import BaseService


class WarehouseService(BaseService):
    _repository = WarehouseRepository()
