from src.presentation.components.widgets import CommonActionsColumn
from src.services.db.order import OrderService


class OrderActionsColumn(CommonActionsColumn):
    service = OrderService()
    topic: str = "order_list_page__refetch"
    components: list[str] = ["delete"]
