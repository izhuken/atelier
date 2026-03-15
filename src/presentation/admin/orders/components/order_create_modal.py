from src.infrastructure.models.order import Order
from src.presentation.components.common import CustomDropdown
from src.presentation.components.widgets import CommonCreateModal
from src.services.db import (
    ClientService,
    ContractorService,
    OrderService,
    WarehouseService,
)


class OrderCreateModal(CommonCreateModal):
    modal_title: str = "Новый заказ"
    topic_name: str = "order_list_page__refetch"
    entity = Order
    entity_service = OrderService

    def __init__(self):

        super().__init__(
            {
                "client_id": CustomDropdown(
                    label="Клиент",
                    service=ClientService(),
                    option_selector="name",
                    expand=True,
                ),
                "contractor_id": CustomDropdown(
                    label="Подрядчик",
                    service=ContractorService(),
                    option_selector="name",
                    expand=True,
                ),
                "company_warehouse_id": CustomDropdown(
                    label="Склад предприятия",
                    service=WarehouseService(),
                    option_selector="name",
                    expand=True,
                ),
                "contractor_warehouse_id": CustomDropdown(
                    label="Склад подрядчика",
                    service=WarehouseService(),
                    option_selector="name",
                    expand=True,
                ),
            }
        )

    def _validate(self, payload):
        assert payload.get("client_id"), "Выберите клиента"
        assert payload.get("contractor_id"), "Выберите подрядчика"
        assert payload.get("company_warehouse_id"), "Выберите склад предприятия"
        assert payload.get("contractor_warehouse_id"), "Выберите склад подрядчика"
