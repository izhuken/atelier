from flet import Row

from src.presentation.components.common import TabButton
from src.services.router import Router


class ProductTabs(Row):
    def __init__(self, router: Router) -> None:
        self.router = router

        super().__init__(
            [
                TabButton("Товары", "/products", self.router),
                TabButton("Размеры", "/products/sizes", self.router),
                TabButton("Цвета", "/products/colors", self.router),
            ]
        )
