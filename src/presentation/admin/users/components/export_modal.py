from typing import Any
from uuid import UUID

from flet import (
    AlertDialog,
    Column,
    FilePicker,
    FontWeight,
    Text,
    TextButton,
    alignment,
)

from src.presentation.components.common import CommonButton, CustomDropdown, toast
from src.presentation.components.styles import Colors
from src.services.db import (
    ContractorService,
    OrderService,
    SQLiteDumper,
    UserService,
    WarehouseService,
    is_uuid,
)


class ExportModal(AlertDialog):
    alert_title: str = "Экспорт данных"
    service: UserService = UserService()
    fields = {
        "order_id": CustomDropdown(
            label="Заказ", service=OrderService(), option_selector="id", expand=True
        ),
        "contractor_id": CustomDropdown(
            label="Подрядчик",
            service=ContractorService(),
            option_selector="name",
            expand=True,
        ),
        "warehouse_id": CustomDropdown(
            label="Склад подрядчика",
            service=WarehouseService(),
            option_selector="name",
            expand=True,
        ),
    }

    def __init__(self, payload: dict):
        self.payload = payload

        super().__init__(
            modal=True,
            adaptive=True,
            title=Text(
                self.alert_title,
                weight=FontWeight.W_600,
                size=32,
                color=Colors.TEXT_DARK,
                expand=True,
                expand_loose=True,
            ),
            content=Column(
                [field for field in self.fields.values()]
                + [
                    CommonButton("Выгрузить", self.__submit),
                ],
                alignment=alignment.Alignment.CENTER,
                height=len(self.fields) * 60 + 60,
            ),
            actions=[
                TextButton("Закрыть", on_click=self.__close),
            ],
            bgcolor=Colors.BACKGROUND,
            actions_alignment=alignment.Alignment.CENTER,
        )

    async def __submit(self, *args, **kwargs):
        file_picker = FilePicker()
        directory = await file_picker.get_directory_path("Выберите папку для экспорта")

        if not directory:
            return toast(self.page, "Папка не выбрана!", "error")

        form_values = self._complect_fields()

        if not form_values.get("order_id"):
            return toast(self.page, "Заказ не выбран!", "error")

        if not form_values.get("contractor_id"):
            return toast(self.page, "Подрядчик не выбран!", "error")

        if not form_values.get("warehouse_id"):
            return toast(self.page, "Склад подрядчика не выбран!", "error")

        form_values = form_values | {
            "export_folder": directory,
            "user_id": self.payload.get("id"),
            "order_id": int(form_values.get("order_id")),
        }

        dumper = SQLiteDumper()

        try:
            dumper.export_for_contractor(**form_values)
        except Exception:
            return toast(self.page, "Ошибка! Не удалось выгрузить данные!", "error")

        self.__close()
        toast(self.page, "Успешно! Данные успешно выгружены!", "success")

    def __close(self, *args, **kwargs):
        for field in self.fields.values():
            field.clean_field()

        self.open = False
        self.page.update()

    def _complect_fields(self) -> dict[str, Any]:
        payload = {}

        for field_name, field_value in self.fields.items():
            if is_uuid(str(field_value.value)):
                payload[field_name] = UUID(field_value.value)
                continue

            payload[field_name] = field_value.value

        return payload
