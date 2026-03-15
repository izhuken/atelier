from flet import Row

from src.presentation.components.common import TabButton
from src.services.router import Router


class InvoiceTabs(Row):
    def __init__(self, invoice_id: str, router: Router) -> None:
        self.router = router

        super().__init__(
            [
                TabButton("Параметры", f"/invoices/{invoice_id}/settings", self.router),
                TabButton("Содержание", f"/invoices/{invoice_id}/content", self.router),
            ]
        )
