from flet import Row

from src.presentation.components.common import TabButton
from src.services.router import Router


class OrderTabs(Row):
    def __init__(self, order_id: str, router: Router) -> None:
        self.router = router

        super().__init__(
            [
                TabButton("Параметры", f"/orders/{order_id}/settings", self.router),
                TabButton("Товары", f"/orders/{order_id}/products", self.router),
                TabButton("Материалы", f"/orders/{order_id}/materials", self.router),
                TabButton("Документы", f"/orders/{order_id}/documents", self.router),
            ]
        )
