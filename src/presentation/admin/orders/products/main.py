from typing import Any

from flet import BorderSide, Column, Container, Padding, Ref, Row, border, padding

from src.presentation.admin.orders.components import (
    ConvertDialog,
    OrderPageTitle,
    OrderProductActionsView,
    OrderProductCreateModal,
    OrderTabs,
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
from src.repository.exc import CreateError, FetchError
from src.services.db import OrderProductService, OrderService
from src.services.lib import excel_like_formatter
from src.services.router import Router


class OrderProductsPage(Row):
    title: str = "Товары"
    topic_name: str = "order_products_list_page__refetch"

    def __init__(self, router: Router, order_id: str):
        self.__order_id = order_id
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
                                            BreadcrumbsConfig("Заказы"),
                                            BreadcrumbsConfig(
                                                f"Заказ №{self.__order_id}"
                                            ),
                                            BreadcrumbsConfig("Товары"),
                                        ],
                                        self.router,
                                    ),
                                    OrderPageTitle(
                                        f"Товары заказа №{self.__order_id}",
                                        self.__order_id,
                                    ),
                                    OrderTabs(self.__order_id, self.router),
                                    Table(
                                        [
                                            TableAccessor(
                                                "Элемент", "product__name", expand=True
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
                                                view=OrderProductActionsView,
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
                                        "Конвертировать товары",
                                        on_click=self.__open_convert_form,
                                    ),
                                    CommonButton(
                                        "Сформировать накладные",
                                        on_click=self.__create_invoices,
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
        _service = OrderProductService()
        paginated_response = await _service.get_all(
            records_per_page=20, page=page, order_id=self.__order_id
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

    async def __open_create_form(self):
        user_create_modal = OrderProductCreateModal(self.__order_id)
        self.page.show_dialog(user_create_modal)

    def __open_convert_form(self):
        dialog = ConvertDialog(self.__order_id)
        self.page.show_dialog(dialog)

    async def __create_invoices(self):
        _service = OrderService()
        try:
            result = await _service.crete_invoices(self.__order_id)
        except (FetchError, CreateError) as e:
            return toast(self.page, str(e), "error")

        if not result:
            return toast(self.page, "Ошибка создания накладных!", "error")

        return toast(self.page, "Накладные успешно созданы!", "success")
