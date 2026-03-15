from typing import Any

from flet import Column, Container, Padding, Ref, Row

from src.presentation.admin.orders.components import (
    OrderPageTitle,
    OrderSettingsEditor,
    OrderTabs,
)
from src.presentation.components.breadcrumbs import Breadcrumbs, BreadcrumbsConfig
from src.presentation.components.common import toast
from src.presentation.components.navbar import NavBar
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.repository.exc import FetchError
from src.services.db import OrderService
from src.services.router import Router


class OrderSettingsPage(Row):
    topic_name: str = "order_settings_page__refetch"

    def __init__(self, router: Router, order_id: str):
        self.router = router
        self.__order_id = order_id
        self.__table_ref = Ref[Table]()

        super().__init__(
            [
                NavBar(router),
                Container(
                    Column(
                        [
                            Breadcrumbs(
                                [
                                    BreadcrumbsConfig("Главная"),
                                    BreadcrumbsConfig("Заказы"),
                                    BreadcrumbsConfig(f"Заказ №{self.__order_id}"),
                                    BreadcrumbsConfig("Параметры"),
                                ],
                                self.router,
                            ),
                            OrderPageTitle(
                                f"Заказ №{self.__order_id}", self.__order_id
                            ),
                            OrderTabs(self.__order_id, self.router),
                            Table(
                                [
                                    TableAccessor("Параметр", "name", expand=True),
                                    TableAccessor(
                                        "Значение",
                                        "label",
                                        expand=True,
                                        view=OrderSettingsEditor,
                                    ),
                                ],
                                ref=self.__table_ref,
                            ),
                        ],
                    ),
                    expand=True,
                    padding=Padding.only(left=20, right=20, top=20, bottom=20),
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

    async def __fetch_data(self):
        try:
            _service = OrderService()
            request = await _service.get_by_id(id=self.__order_id)
        except FetchError as e:
            return toast(self.page, f"Ошибка! {e.message}", "error")

        payload = TableData(
            [
                {
                    "order_id": self.__order_id,
                    "name": "Клиент",
                    "label": "client",
                    "field": "client_id",
                    "value": request.client_id,
                },
                {
                    "order_id": self.__order_id,
                    "name": "Подрядчик",
                    "label": "contractor",
                    "field": "contractor_id",
                    "value": request.contractor_id,
                },
                {
                    "order_id": self.__order_id,
                    "name": "Склад компании",
                    "label": "company_warehouse",
                    "field": "company_warehouse_id",
                    "value": request.company_warehouse_id,
                },
                {
                    "order_id": self.__order_id,
                    "name": "Склад подрядчика",
                    "label": "contractor_warehouse",
                    "field": "contractor_warehouse_id",
                    "value": request.contractor_warehouse_id,
                },
            ]
        )

        try:
            self.__table_ref.current.refresh(payload)
        except Exception:
            pass
