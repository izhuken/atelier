from src.infrastructure.models import Order

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class OrderRepository(BaseSQLAlchemyRepository):
    model = Order
    additional_tables = ["client", "contractor", "contractor_warehouse"]
