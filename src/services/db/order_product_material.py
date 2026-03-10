from src.repository import OrderProductMaterialRepository

from ._base_service import BaseService


class OrderProductMaterialService(BaseService):
    _repository = OrderProductMaterialRepository()
