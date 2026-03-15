from typing import Any

from flet import Ref

from src.presentation.admin.invoices.components import (
    InvoiceActionsView,
    InvoiceCreateModal,
)
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.page import TablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.services.db import InvoiceService
from src.services.lib import (
    invoice_type_to_human_readable,
    stored_type_to_human_readable,
)
from src.services.router import Router


class InvoicesPage(TablePage):
    title: str = "Накладные"
    topic_name: str = "invoice_list_page__refetch"

    def __init__(self, router: Router):
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                Table(
                    [
                        TableAccessor("№", "id", width=60),
                        TableAccessor(
                            "Тип",
                            "invoice_type",
                            value=lambda x: invoice_type_to_human_readable(
                                x.get("invoice_type"), title=True
                            ).capitalize(),
                            expand=True,
                        ),
                        TableAccessor(
                            "Наполнение",
                            "stored_type",
                            value=lambda x: stored_type_to_human_readable(
                                x.get("stored_type")
                            ).capitalize(),
                            expand=True,
                        ),
                        TableAccessor(
                            "Проведена",
                            "is_approved",
                            value=lambda x: "Да" if x.get("is_approved") else "Нет",
                            width=180,
                        ),
                        TableAccessor(
                            "Действия", "actions", width=90, view=InvoiceActionsView
                        ),
                    ],
                    topic_name=self.topic_name,
                    on_add=self.__open_create_form,
                    on_row_click=self.__navigate_to_settings,
                    ref=self.__table_ref,
                ),
            ],
            breadcrumbs=[
                BreadcrumbsConfig("Главная"),
                BreadcrumbsConfig("Накладные", "/invoices"),
            ],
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
        paginated_response = await _service.get_all(
            records_per_page=20, page=page, order_by="-id"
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

    def __open_create_form(self):
        create_modal = InvoiceCreateModal()
        self.page.show_dialog(create_modal)

    def __navigate_to_settings(self, payload: dict) -> None:
        self.router.go(f"/invoices/{payload.get('id')}/settings")
