from flet import (
    AlertDialog,
    Alignment,
    Column,
    Container,
    Dropdown,
    DropdownOption,
    FontWeight,
    Ref,
    Text,
    TextButton,
    TextField,
)

from src.infrastructure.models import InvoiceType, StoredType
from src.presentation.components.common import CommonButton, toast
from src.presentation.components.styles import Colors
from src.repository.exc import CreateError
from src.services.db import InvoiceService, WarehouseService, to_uuid


class InvoiceCreateModal(AlertDialog):
    entity_service = InvoiceService()
    warehouse_service = WarehouseService()
    topic_name = "invoice_list_page__refetch"
    fields: dict[str, Ref[Dropdown]] = {
        "sender_person": Ref[TextField](),
        "recipient_person": Ref[TextField](),
        "stored_type": Ref[Dropdown](),
        "invoice_type": Ref[Dropdown](),
        "sender_warehouse": Ref[Dropdown](),
        "recipient_warehouse": Ref[Dropdown](),
    }

    def __init__(self):
        self.__button_ref = Ref[CommonButton]()
        self.__container_ref = Ref[Container]()

        super().__init__(
            modal=True,
            adaptive=True,
            title=Text(
                "Создание накладной",
                weight=FontWeight.W_600,
                size=32,
                color=Colors.TEXT_DARK,
            ),
            content=Container(
                Column(
                    [
                        TextField(
                            label="Отправитель",
                            color=Colors.TEXT_DARK,
                            width=400,
                            height=60,
                            ref=self.fields["sender_person"],
                        ),
                        TextField(
                            label="Получатель",
                            color=Colors.TEXT_DARK,
                            width=400,
                            height=60,
                            ref=self.fields["recipient_person"],
                        ),
                        Dropdown(
                            label="Тип накладной",
                            height=60,
                            expand=True,
                            ref=self.fields["invoice_type"],
                            color=Colors.TEXT_DARK,
                            bgcolor=Colors.BACKGROUND,
                            width=400,
                            on_select=self.__change_invoice_type,
                        ),
                        Dropdown(
                            label="Тип состава",
                            height=60,
                            expand=True,
                            ref=self.fields["stored_type"],
                            color=Colors.TEXT_DARK,
                            bgcolor=Colors.BACKGROUND,
                            width=400,
                        ),
                        Dropdown(
                            label="Склад отправления",
                            height=60,
                            expand=True,
                            ref=self.fields["sender_warehouse"],
                            color=Colors.TEXT_DARK,
                            bgcolor=Colors.BACKGROUND,
                            width=400,
                            visible=False,
                        ),
                        Dropdown(
                            label="Склад назначения",
                            height=60,
                            expand=True,
                            ref=self.fields["recipient_warehouse"],
                            color=Colors.TEXT_DARK,
                            bgcolor=Colors.BACKGROUND,
                            width=400,
                            visible=False,
                        ),
                        CommonButton(
                            "Создать", self.on_add, disabled=True, ref=self.__button_ref
                        ),
                    ],
                    alignment=Alignment.CENTER,
                ),
                expand=0,
                height=320,
                width=400,
                alignment=Alignment.CENTER,
                ref=self.__container_ref,
            ),
            actions=[
                TextButton(
                    "Закрыть",
                    on_click=lambda _: self.page.pop_dialog(),
                ),
            ],
            bgcolor=Colors.BACKGROUND,
            actions_alignment=Alignment.CENTER,
        )

    def did_mount(self):
        self.page.run_task(self.load_select_data)

    async def load_select_data(self):
        warehouses = await self.warehouse_service.get_all(records_per_page=10000)

        warehouses_options = [
            DropdownOption(
                key=str(warehouse.id),
                text=warehouse.name,
                content=Text(warehouse.name, color="black"),
            )
            for warehouse in warehouses.data
        ]

        self.fields["invoice_type"].current.options = [
            DropdownOption(
                text="Приходная",
                content=Text("Приходная", color="black"),
                key=InvoiceType.INCOMING.value,
            ),
            DropdownOption(
                text="Передача",
                content=Text("Передача", color="black"),
                key=InvoiceType.TRANSFER.value,
            ),
            DropdownOption(
                text="Списание",
                content=Text("Списание", color="black"),
                key=InvoiceType.OUTGOING.value,
            ),
        ]
        self.fields["stored_type"].current.options = [
            DropdownOption(
                text="Товары", content=Text("Товары", color="black"), key="product"
            ),
            DropdownOption(
                text="Материалы",
                content=Text("Материалы", color="black"),
                key="material",
            ),
        ]
        self.fields["sender_warehouse"].current.options = warehouses_options
        self.fields["recipient_warehouse"].current.options = warehouses_options

        self.fields["invoice_type"].current.update()
        self.fields["stored_type"].current.update()
        self.fields["sender_warehouse"].current.update()
        self.fields["recipient_warehouse"].current.update()

    async def on_add(self, *args, **kwargs):
        try:
            await self.entity_service.create(
                {
                    "invoice_type": self.__text_to_invoice_type(
                        self.fields["invoice_type"].current.value
                    ),
                    "stored_type": StoredType.MATERIAL
                    if self.fields["stored_type"].current.value == "material"
                    else StoredType.PRODUCT,
                    "sender_warehouse_id": to_uuid(
                        self.fields["sender_warehouse"].current.value
                    ),
                    "recipient_warehouse_id": to_uuid(
                        self.fields["recipient_warehouse"].current.value
                    ),
                    "sender_person": self.fields["sender_person"].current.value,
                    "recipient_person": self.fields["recipient_person"].current.value,
                }
            )
        except CreateError as e:
            return toast(self.page, f"Ошибка! {e}", "error")

        self.close()
        toast(self.page, "Успешно! Объект успешно создан!", "success")
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")

    def close(self, *args, **kwargs):
        for field in self.fields.values():
            field.current.value = ""

        self.page.pop_dialog()

    def __change_invoice_type(self):
        if self.fields["invoice_type"].current.value == InvoiceType.INCOMING.value:
            self.fields["recipient_warehouse"].current.visible = True
            self.fields["sender_warehouse"].current.visible = False
            self.__container_ref.current.height = 400
            self.fields["sender_warehouse"].current.update()
        elif self.fields["invoice_type"].current.value == InvoiceType.OUTGOING.value:
            self.fields["recipient_warehouse"].current.visible = False
            self.fields["sender_warehouse"].current.visible = True
            self.__container_ref.current.height = 400
            self.fields["recipient_warehouse"].current.update()
        elif self.fields["invoice_type"].current.value == InvoiceType.TRANSFER.value:
            self.fields["recipient_warehouse"].current.visible = True
            self.fields["sender_warehouse"].current.visible = True
            self.__container_ref.current.height = 480
            self.fields["recipient_warehouse"].current.update()
            self.fields["sender_warehouse"].current.update()

        self.__button_ref.current.enable()
        self.__container_ref.current.update()

    def __text_to_invoice_type(self, text: str) -> InvoiceType:
        if text == InvoiceType.INCOMING.value:
            return InvoiceType.INCOMING
        elif text == InvoiceType.OUTGOING.value:
            return InvoiceType.OUTGOING
        elif text == InvoiceType.TRANSFER.value:
            return InvoiceType.TRANSFER
        return None
