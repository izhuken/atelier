from uuid import UUID

from flet import Row

from src.presentation.components.common import TabButton
from src.services.router import Router


class WarehouseTabs(Row):
    def __init__(self, warehouse_id: str | UUID, router: Router) -> None:
        self.router = router

        super().__init__(
            [
                TabButton(
                    "Материалы", f"/warehouses/{warehouse_id}/materials", self.router
                ),
                TabButton(
                    "Товары", f"/warehouses/{warehouse_id}/products", self.router
                ),
            ]
        )
