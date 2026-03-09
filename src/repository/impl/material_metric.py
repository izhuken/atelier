from src.infrastructure.models import MaterialMetric

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class MaterialMetricRepository(BaseSQLAlchemyRepository):
    model = MaterialMetric
