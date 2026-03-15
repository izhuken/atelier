from asyncio import create_task

from flet import Dropdown, DropdownOption, Text, border

from src.presentation.components.common import toast
from src.presentation.components.styles import Colors
from src.repository.exc.update import UpdateError
from src.services.db import (
    BaseService,
    ClientService,
    ContractorService,
    OrderService,
    WarehouseService,
    to_uuid,
)


class OrderDropdownPicker(Dropdown):
    service: BaseService

    def __init__(self, payload: dict, *args, **kwargs):
        self.payload = payload
        self.order_service = OrderService()

        if "warehouse" in self.payload.get("label", ""):
            self.service = WarehouseService()
        elif self.payload.get("label") == "contractor":
            self.service = ContractorService()
        elif self.payload.get("label") == "client":
            self.service = ClientService()

        super().__init__(
            hint_text=self.payload.get("name"),
            expand=True,
            enable_filter=True,
            border=border.all(0),
            border_color=Colors.TRANSPARENT,
            bgcolor=Colors.WHITE,
            color=Colors.TEXT_DARK,
            on_select=self.__value_changed,
        )

        create_task(self.load_options())

    async def load_options(self):
        request = await self.service.get_all(records_per_page=10000)

        self.options = []

        self.options = [
            DropdownOption(
                key=str(option.id),
                text=option.name,
                content=Text(option.name, color="black"),
            )
            for option in request.data
        ]

        self.value = str(self.payload.get("value"))

        self.update()

    async def __value_changed(self, *args, **kwargs):
        update_data = {}
        update_data[self.payload.get("field")] = to_uuid(self.value)

        try:
            await self.order_service.update(
                id=self.payload.get("order_id"),
                data=update_data,
            )
        except UpdateError:
            return toast(self.page, "Ошибка!", "error")

        return toast(self.page, "Успешно!", "success")
