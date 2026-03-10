from src.repository import ContractorRepository

from ._base_service import BaseService


class ContractorService(BaseService):
    _repository = ContractorRepository()
