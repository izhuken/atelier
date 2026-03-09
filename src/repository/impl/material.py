from src.infrastructure.models import Material

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class MaterialRepository(BaseSQLAlchemyRepository):
    model = Material
    additional_tables = ["metric"]
