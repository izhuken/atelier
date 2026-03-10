from src.repository import ProductSizeRepository

from ._base_service import BaseService


class ProductSizeService(BaseService):
    _repository = ProductSizeRepository()
