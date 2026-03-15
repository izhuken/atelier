from typing import Any

from flet import Ref

from src.presentation.admin.materials.components import (
    MaterialActionsView,
    MaterialCreateModal,
    MaterialTabs,
)
from src.presentation.components.breadcrumbs import BreadcrumbsConfig
from src.presentation.components.page import TablePage
from src.presentation.components.table import (
    Table,
    TableAccessor,
    TableData,
    TableRefreshEvent,
)
from src.services.db import MaterialService
from src.services.router import Router


class MaterialsPage(TablePage):
    title: str = "Материалы"
    topic_name: str = "material_list_page__refetch"

    def __init__(self, router: Router):
        self.__table_ref = Ref[Table]()

        super().__init__(
            title=self.title,
            router=router,
            content=[
                MaterialTabs(router),
                Table(
                    [
                        TableAccessor("Наименование", "name", expand=True),
                        TableAccessor("Единица измерения", "metric__name", width=180),
                        TableAccessor(
                            "Действия", "actions", width=90, view=MaterialActionsView
                        ),
                    ],
                    topic_name=self.topic_name,
                    on_add=self.__open_create_form,
                    ref=self.__table_ref,
                ),
            ],
            breadcrumbs=[
                BreadcrumbsConfig("Главная"),
                BreadcrumbsConfig("Материалы", "/materials"),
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
        _service = MaterialService()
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
        user_create_modal = MaterialCreateModal()
        self.page.show_dialog(user_create_modal)
