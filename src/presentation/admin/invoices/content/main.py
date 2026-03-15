from typing import Any

from flet import BorderSide, Column, Container, Padding, Ref, Row, border, padding

from src.presentation.admin.invoices.components import (
    InvoiceItemsActionsView,
    InvoiceItemsCreateModal,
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
from src.repository.exc import FetchError
from src.services.db import InvoiceItemsService, InvoiceService, to_uuid
from src.services.exc import ProcessingError
from src.services.lib import excel_like_formatter, invoice_type_to_human_readable
from src.services.router import Router


class InvoiceItemsPage(Row):
    title: str = "Содержание"
    topic_name: str = "invoice_items_list_page__refetch"

    def __init__(self, router: Router, invoice_id: str):
        self.__invoice_id = to_uuid(invoice_id)
        self.__title_ref = Ref[PageTitle]()
        self.__table_ref = Ref[Table]()
        self.router = router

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
                                            BreadcrumbsConfig("Накладные", "/invoices"),
                                            BreadcrumbsConfig(
                                                "Содержание",
                                                f"/invoices/{self.__invoice_id}/content",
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
                                                "Элемент", "item__name", expand=True
                                            ),
                                            TableAccessor(
                                                "Количество",
                                                "quantity",
                                                value=lambda x: excel_like_formatter(
                                                    x.get("quantity")
                                                ),
                                                width=180,
                                            ),
                                            TableAccessor(
                                                "Действия",
                                                "actions",
                                                width=90,
                                                view=InvoiceItemsActionsView,
                                            ),
                                        ],
                                        topic_name=self.topic_name,
                                        on_add=self.__open_create_form,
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
                                    CommonButton(
                                        "Провести", on_click=self.__approve_invoice
                                    ),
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
        _service = InvoiceItemsService()
        paginated_response = await _service.get_all(
            records_per_page=20, page=page, invoice_id=self.__invoice_id
        )
        self.__table_ref.current.refresh(
            TableData(
                data=[entity.to_dict() for entity in paginated_response.data],
                has_next=paginated_response.has_next,
                has_previous=paginated_response.has_previous,
                page=paginated_response.current_page,
                total_pages=paginated_response.total_pages,
            )
        )

        _service = InvoiceService()

        try:
            invoice = await _service.get_by_id(id=self.__invoice_id)
        except FetchError:
            return toast(self.page, "Ошибка загрузки данных!", "error")

        self.__title_ref.current.value = f"{invoice_type_to_human_readable(invoice.invoice_type, title=True).capitalize()} № {invoice.id} от {invoice.created_at:%d/%m/%y}"
        self.__title_ref.current.update()

    async def __open_create_form(self):
        _service = InvoiceService()
        try:
            invoice = await _service.get_by_id(self.__invoice_id)
        except FetchError:
            return toast(self.page, "Ошибка! Накладная не найдена!", "error")

        user_create_modal = InvoiceItemsCreateModal(invoice)
        self.page.show_dialog(user_create_modal)

    async def __approve_invoice(self):
        _service = InvoiceService()

        try:
            result = await _service.approve(self.__invoice_id)
        except (FetchError, ProcessingError, ValueError) as e:
            return toast(self.page, str(e), "error")

        if not result:
            return toast(self.page, "Накладная не изменена!", "info")

        return toast(self.page, "Накладная успешно проверена!", "success")
