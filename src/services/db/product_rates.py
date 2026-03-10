from src.repository import ProductRatesRepository

from ._base_service import BaseService


class ProductRatesService(BaseService):
    _repository = ProductRatesRepository()
