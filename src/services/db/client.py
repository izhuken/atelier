from src.repository import ClientRepository

from ._base_service import BaseService


class ClientService(BaseService):
    _repository = ClientRepository()
