from src.infrastructure.models import Contractor

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class ContractorRepository(BaseSQLAlchemyRepository):
    model = Contractor
