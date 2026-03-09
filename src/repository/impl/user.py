from src.infrastructure.models import User

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class UserRepository(BaseSQLAlchemyRepository):
    model = User
