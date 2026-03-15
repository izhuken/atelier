from flet import (
    Dropdown,
    DropdownOption,
    FontWeight,
    InputBorder,
    Ref,
    Row,
    Text,
    margin,
    padding,
)

from src.infrastructure.models.order_status import OrderStatus
from src.presentation.components.common.spacer import Spacer
from src.presentation.components.styles import Colors
from src.services.db.order import OrderService


class OrderPageTitle(Row):
    def __init__(self, title: str, order_id: int):
        self.__order_id = order_id
        self.__dropdown_ref = Ref[Dropdown]()

        super().__init__(
            [
                Text(
                    title,
                    size=32,
                    weight=FontWeight.W_600,
                    color=Colors.TEXT_DARK,
                ),
                Spacer(),
                Dropdown(
                    content_padding=padding.only(left=8, right=8, top=5, bottom=5),
                    border=InputBorder.OUTLINE,
                    border_radius=5,
                    border_width=1,
                    options=[
                        DropdownOption(
                            key=OrderStatus.BACKLOG,
                            text="Создан",
                        ),
                        DropdownOption(
                            key=OrderStatus.IN_PROGRESS,
                            text="В работе",
                        ),
                        DropdownOption(
                            key=OrderStatus.COMPLETED,
                            text="Выполнен",
                        ),
                    ],
                    ref=self.__dropdown_ref,
                    color=Colors.TEXT_DARK,
                    on_select=self.__change_status,
                ),
            ],
            margin=margin.only(bottom=5),
        )

    def did_mount(self):
        self.page.run_task(self.__fetch_data)

    async def __fetch_data(self):
        order_service = OrderService()
        order = await order_service.get_by_id(self.__order_id)
        self.__dropdown_ref.current.value = order.status
        self.__dropdown_ref.current.update()

    async def __change_status(self, *args, **kwargs):
        order_service = OrderService()
        await order_service.update(
            self.__order_id, {"status": OrderStatus(self.__dropdown_ref.current.value)}
        )
        self.__dropdown_ref.current.update()
