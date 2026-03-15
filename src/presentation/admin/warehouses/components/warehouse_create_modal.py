from src.infrastructure.models import Warehouse
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonCreateModal
from src.services.db import WarehouseService


class WarehouseCreateModal(CommonCreateModal):
    modal_title: str = "Новый склад"
    topic_name: str = "warehouse_list_page__refetch"
    entity = Warehouse
    entity_service = WarehouseService

    def __init__(self):
        super().__init__(
            {
                "name": CommonInput(label="Наименование"),
                "address": CommonInput(label="Адрес"),
            }
        )

    def _validate(self, payload: dict):
        assert len(payload.get("name")) > 0, "Наименование не может быть пустым"
        assert len(payload.get("address")) > 0, "Адрес не может быть пустым"
