from src.infrastructure.models import Client

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ClientRepository(BaseSQLAlchemyRepository):
    model = Client
