from src.repository import MaterialRepository

from ._base_service import BaseService


class MaterialService(BaseService):
    _repository = MaterialRepository()
