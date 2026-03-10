from src.repository import ProductColorRepository

from ._base_service import BaseService


class ProductColorService(BaseService):
    _repository = ProductColorRepository()
