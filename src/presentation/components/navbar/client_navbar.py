from flet import Column, Container, Divider, Image, Row, padding

from src.presentation.components import Colors
from src.presentation.components.common import Spacer
from src.presentation.components.common.toaster import toast
from src.presentation.lib import assets
from src.services.db.order import OrderService
from src.services.db.warehouse import WarehouseService
from src.services.router import Router

from .client_button import NavButton
from .client_footer import ClientNavFooter


class ClientNavBar(Container):
    def __init__(self, router: Router):
        self.router = router

        super().__init__(
            Column(
                controls=[
                    Container(
                        Row(
                            [
                                Image(
                                    assets("icons/logo.svg"),
                                    height=30,
                                )
                            ],
                        ),
                        padding=padding.only(top=20, left=100),
                    ),
                    Divider(color=Colors.WHITE, thickness=1),
                    Container(
                        Column(
                            controls=[
                                NavButton(
                                    "Заказ",
                                    "icons/orders.svg",
                                    "/orders",
                                    self.router,
                                    self.__navigate_to_order,
                                ),
                                NavButton(
                                    "Склад",
                                    "icons/warehouses.svg",
                                    "/warehouses",
                                    self.router,
                                    self.__navigate_to_warehouse,
                                ),
                                Spacer(),
                            ],
                        ),
                        expand=True,
                        padding=padding.only(left=10, right=10),
                    ),
                    ClientNavFooter(),
                ],
            ),
            adaptive=True,
            bgcolor=Colors.BLUE_DARK,
            width=270,
        )

    async def __navigate_to_order(self, *args, **kwargs):
        _service = OrderService()
        orders = await _service.get_all(records_per_page=1)

        if len(orders.data) != 1:
            return toast(
                self.page, "Ошибка приложения! Обратитесь к администратору!", "error"
            )

        return self.router.go(f"/orders/{orders.data[0].id}/settings")

    async def __navigate_to_warehouse(self):
        _service = WarehouseService()
        warehouses = await _service.get_all(records_per_page=1)

        if len(warehouses.data) != 1:
            return toast(
                self.page, "Ошибка приложения! Обратитесь к администратору!", "error"
            )

        return self.router.go(f"/warehouses/{warehouses.data[0].id}/materials")
