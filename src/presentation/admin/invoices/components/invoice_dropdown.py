from flet import Dropdown, DropdownOption, Text, border

from src.services.db import (
    BaseService,
    InvoiceService,
    OrderService,
    WarehouseService,
)

# from src.services.db import OrderService


class InvoiceDropdownPicker(Dropdown):
    service: BaseService

    def __init__(self, payload: dict, *args, **kwargs):
        self.payload = payload
        self.invoice_service = InvoiceService()

        if "warehouse" in self.payload.get("label", ""):
            self.service = WarehouseService()
        elif self.payload.get("label") == "order":
            self.service = OrderService()

        super().__init__(
            hint_text=self.payload.get("name"),
            expand=True,
            editable=True,
            enable_filter=True,
            border=border.all(0),
            border_color="transparent",
            bgcolor="white",
            color="black",
            ref=self.payload.get("ref"),
        )

    def did_mount(self):
        self.page.run_task(self.__load_options)

    async def __load_options(self):
        request = await self.service.get_all(records_per_page=10000)

        self.options = []

        self.options = [
            DropdownOption(
                key=str(option.id),
                text=self.__get_option_name(option),
                content=Text(self.__get_option_name(option), color="black"),
            )
            for option in request.data
        ]

        self.value = str(self.payload.get("value"))
        self.update()

    def __get_option_name(self, option) -> str:
        if hasattr(option, "name"):
            return option.name
        return f"Заказ {option.id}"
