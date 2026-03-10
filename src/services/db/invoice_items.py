from src.repository import InvoiceItemsRepository

from ._base_service import BaseService


class InvoiceItemsService(BaseService):
    _repository = InvoiceItemsRepository()
