from typing import Any

from flet import Ref

from src.infrastructure.models.order_status import OrderStatus
from src.presentation.admin.orders.components import OrderCreateModal
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.page import TablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.services.db import OrderService
from src.services.router import Router


class OrdersPage(TablePage):
    title: str = "Заказы"
    topic_name: str = "order_list_page__refetch"

    def __init__(self, router: Router):
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                Table(
                    [
                        TableAccessor("№", "id", width=60),
                        TableAccessor("Заказчик", "client__name", expand=True),
                        TableAccessor("Подрядчик", "contractor__name", expand=True),
                        TableAccessor(
                            "Статус",
                            "status",
                            value=self.__order_status_to_human_readable,
                            width=180,
                        ),
                    ],
                    topic_name=self.topic_name,
                    on_row_click=self.__navigate_to_settings,
                    on_add=self.__open_create_form,
                    ref=self.__table_ref,
                )
            ],
            breadcrumbs=[
                BreadcrumbsConfig("Главная"),
                BreadcrumbsConfig("Заказы", "/orders"),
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
        order_service = OrderService()
        paginated_response = await order_service.get_all(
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
        create_modal = OrderCreateModal()
        self.page.show_dialog(create_modal)

    def __navigate_to_settings(self, payload: dict):
        self.router.go(f"/orders/{payload.get('id')}/settings")

    def __order_status_to_human_readable(self, payload: dict):
        order_status = payload.get("status")
        if order_status == OrderStatus.BACKLOG:
            return "Создан"
        elif order_status == OrderStatus.IN_PROGRESS:
            return "В работе"
        elif order_status == OrderStatus.COMPLETED:
            return "Выполнен"
