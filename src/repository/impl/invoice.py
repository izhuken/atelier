from src.infrastructure.models import Invoice

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class InvoiceRepository(BaseSQLAlchemyRepository):
    model = Invoice
