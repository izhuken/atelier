from src.infrastructure.models import InvoiceSnapshot

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class InvoiceSnapshotRepository(BaseSQLAlchemyRepository):
    model = InvoiceSnapshot
