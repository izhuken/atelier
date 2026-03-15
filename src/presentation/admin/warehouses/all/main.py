from typing import Any

from flet import Ref

from src.presentation.admin.warehouses.components import (
    WarehouseActionsView,
    WarehouseCreateModal,
)
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.page import TablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.services.db import WarehouseService
from src.services.router import Router


class WarehousesPage(TablePage):
    title: str = "Склады"
    topic_name: str = "warehouse_list_page__refetch"

    def __init__(self, router: Router):
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                Table(
                    [
                        TableAccessor("Наименование", "name", width=270),
                        TableAccessor("Адрес", "address", expand=True),
                        TableAccessor(
                            "Действия", "actions", width=90, view=WarehouseActionsView
                        ),
                    ],
                    topic_name=self.topic_name,
                    on_add=self.__open_create_form,
                    on_row_click=self.__navigate_to_materials,
                    ref=self.__table_ref,
                ),
            ],
            breadcrumbs=[
                BreadcrumbsConfig("Главная"),
                BreadcrumbsConfig("Склады", "/Warehouses"),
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
        _service = WarehouseService()
        paginated_response = await _service.get_all(records_per_page=20, page=page)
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
        warehouse_create_modal = WarehouseCreateModal()
        self.page.show_dialog(warehouse_create_modal)

    def __navigate_to_materials(self, payload: dict):
        self.router.go(f"/warehouses/{payload.get('id')}/materials")
