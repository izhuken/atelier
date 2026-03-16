from typing import Any

from flet import Ref

from src.presentation.client.orders.components import OrderTabs
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.common import toast
from src.presentation.components.page import ClientTablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.repository.exc import FetchError
from src.services.db import OrderService
from src.services.router import Router


class OrderSettingsPage(ClientTablePage):
    title: str = "Заказ"
    topic_name: str = "order_settings_page__refetch"

    def __init__(self, router: Router, order_id: str):
        self.__order_id = order_id
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                OrderTabs(self.__order_id, router),
                Table(
                    [
                        TableAccessor("Параметр", "name", expand=True),
                        TableAccessor("Значение", "value", expand=True),
                    ],
                    ref=self.__table_ref,
                ),
            ],
            breadcrumbs=[
                BreadcrumbsConfig(f"Заказ №{self.__order_id}"),
                BreadcrumbsConfig("Параметры"),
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

    async def __fetch_data(self):
        try:
            _service = OrderService()
            request = await _service.get_by_id(id=self.__order_id)
        except FetchError as e:
            return toast(self.page, f"Ошибка! {e.message}", "error")

        payload = TableData(
            [
                {"name": "Подрядчик", "value": request.contractor.name},
                {"name": "Склад", "value": request.contractor_warehouse.name},
            ]
        )

        try:
            self.__table_ref.current.refresh(payload)
        except Exception:
            pass
