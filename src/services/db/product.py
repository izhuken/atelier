from src.repository import ProductRepository

from ._base_service import BaseService


class ProductService(BaseService):
    _repository = ProductRepository()
