from typing import Any

from flet import Ref

from src.presentation.admin.warehouses.components import (
    WarehouseTabs,
)
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.page import TablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.services.db import StorageService
from src.services.lib import excel_like_formatter
from src.services.router import Router


class WarehouseMaterialsPage(TablePage):
    title: str = "Материалы"
    topic_name: str = "warehouse_materials_list_page__refetch"

    def __init__(self, router: Router, warehouse_id: str):
        self.__warehouse_id = warehouse_id
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                WarehouseTabs(self.__warehouse_id, router),
                Table(
                    [
                        TableAccessor("Наименование", "material__name", expand=True),
                        TableAccessor(
                            "Количество",
                            "quantity",
                            value=lambda x: excel_like_formatter(x.get("quantity")),
                            width=180,
                        ),
                    ],
                    topic_name=self.topic_name,
                    ref=self.__table_ref,
                ),
            ],
            breadcrumbs=[
                BreadcrumbsConfig("Главная"),
                BreadcrumbsConfig("Склады", "/warehouses"),
                BreadcrumbsConfig(
                    "Материалы", f"/warehouses/{self.__warehouse_id}/materials"
                ),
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
        _service = StorageService()
        paginated_response = await _service.fetch_materials(
            self.__warehouse_id, records_per_page=20, page=page, positive=True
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
