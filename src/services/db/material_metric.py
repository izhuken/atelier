from src.repository import MaterialMetricRepository

from ._base_service import BaseService


class MaterialMetricService(BaseService):
    _repository = MaterialMetricRepository()
