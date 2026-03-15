from typing import Any

from flet import BorderSide, Column, Container, Padding, Ref, Row, border, padding

from src.infrastructure.models import InvoiceType
from src.presentation.admin.invoices.components import (
    InvoiceSettingsEditor,
    InvoiceTabs,
)
from src.presentation.components.breadcrumbs import Breadcrumbs, BreadcrumbsConfig
from src.presentation.components.common import CommonButton, Spacer, toast
from src.presentation.components.navbar import NavBar
from src.presentation.components.page import PageTitle
from src.presentation.components.styles import Colors
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.repository.exc import FetchError, UpdateError
from src.services.db import InvoiceService, is_uuid, to_uuid
from src.services.lib import invoice_type_to_human_readable
from src.services.router import Router


class InvoiceSettingsPage(Row):
    topic_name: str = "invoice_list_page__refetch"

    def __init__(self, router: Router, invoice_id: str):
        self.router = router
        self.__invoice_id = invoice_id
        self.__title_ref = Ref[PageTitle]()
        self.__table_ref = Ref[Table]()

        super().__init__(
            [
                NavBar(router),
                Column(
                    [
                        Container(
                            Column(
                                [
                                    Breadcrumbs(
                                        [
                                            BreadcrumbsConfig("Главная"),
                                            BreadcrumbsConfig("Накладные"),
                                            BreadcrumbsConfig(
                                                f"Накладная №{self.__invoice_id}"
                                            ),
                                        ],
                                        self.router,
                                    ),
                                    PageTitle(
                                        f"Накладная № {self.__invoice_id}",
                                        self.__title_ref,
                                    ),
                                    InvoiceTabs(self.__invoice_id, self.router),
                                    Table(
                                        [
                                            TableAccessor(
                                                "Параметр", "name", expand=True
                                            ),
                                            TableAccessor(
                                                "Значение",
                                                "label",
                                                expand=True,
                                                view=InvoiceSettingsEditor,
                                            ),
                                        ],
                                        ref=self.__table_ref,
                                    ),
                                ],
                            ),
                            expand=True,
                            padding=Padding.only(left=20, right=20, top=20, bottom=20),
                        ),
                        Container(
                            Row(
                                [
                                    Spacer(),
                                    CommonButton("Сохранить", self.__save_invoice_data),
                                ]
                            ),
                            height=70,
                            border=border.only(top=BorderSide(1, Colors.GRAY_DISABLED)),
                            padding=padding.only(right=20),
                        ),
                    ],
                    expand=True,
                ),
            ],
            spacing=0,
        )

    def did_mount(self):
        self.page.run_task(self.__fetch_data)
        self.page.pubsub.subscribe_topic(self.topic_name, self.__handle_message)

    def will_unmount(self):
        self.page.pubsub.unsubscribe_topic(self.topic_name)

    async def __handle_message(self, topic: str, data: Any):
        if isinstance(data, TableRefreshEvent):
            return await self.__fetch_data(data.next_page)

        return await self.__fetch_data()

    async def __fetch_data(self, page: int = 0):
        _service = InvoiceService()

        try:
            invoice = await _service.get_by_id(id=self.__invoice_id)
        except FetchError:
            return toast(self.page, "Ошибка загрузки данных!", "error")

        required_rows = [
            {
                "invoice_id": self.__invoice_id,
                "name": "Отправитель",
                "label": "sender_person",
                "field": "sender_person",
                "value": invoice.sender_person,
                "ref": Ref(),
            },
            {
                "invoice_id": self.__invoice_id,
                "name": "Получатель",
                "label": "recipient_person",
                "field": "recipient_person",
                "value": invoice.recipient_person,
                "ref": Ref(),
            },
            {
                "invoice_id": self.__invoice_id,
                "name": "Заказ",
                "label": "order",
                "field": "order_id",
                "value": invoice.order_id,
                "ref": Ref(),
            },
        ]

        if (
            invoice.invoice_type == InvoiceType.INCOMING
            or invoice.invoice_type == InvoiceType.TRANSFER
        ):
            required_rows.append(
                {
                    "invoice_id": self.__invoice_id,
                    "name": "Склад назначения",
                    "label": "recipient_warehouse",
                    "field": "recipient_warehouse_id",
                    "value": invoice.recipient_warehouse_id,
                    "ref": Ref(),
                }
            )

        if (
            invoice.invoice_type == InvoiceType.OUTGOING
            or invoice.invoice_type == InvoiceType.TRANSFER
        ):
            required_rows.append(
                {
                    "invoice_id": self.__invoice_id,
                    "name": "Склад отправления",
                    "label": "sender_warehouse",
                    "field": "sender_warehouse_id",
                    "value": invoice.sender_warehouse_id,
                    "ref": Ref(),
                }
            )

        payload = TableData(required_rows)

        self.__title_ref.current.value = f"{invoice_type_to_human_readable(invoice.invoice_type, title=True).capitalize()} № {invoice.id} от {invoice.created_at:%d/%m/%y}"

        self.__title_ref.current.update()
        self.__table_ref.current.refresh(payload)

    async def __save_invoice_data(self):
        text_refs = list(
            filter(
                lambda x: x.get("ref") is not None,
                map(
                    lambda x: {"label": x.get("field"), "ref": x.get("ref")},
                    self.__table_ref.current.payload.data,
                ),
            )
        )

        payload = {
            i.get("label"): to_uuid(i.get("ref").current.value)
            if is_uuid(i.get("ref").current.value)
            else i.get("ref").current.value
            for i in text_refs
        }

        _service = InvoiceService()
        try:
            await _service.update(self.__invoice_id, payload)
        except UpdateError:
            return toast(self.page, "Ошибка сохранения данных!", "error")

        self.page.run_task(self.__fetch_data)
        return toast(self.page, "Данные успешно сохранены!", "success")
