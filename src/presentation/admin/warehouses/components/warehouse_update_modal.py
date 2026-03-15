from src.infrastructure.models import Warehouse
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonUpdateModal
from src.services.db import WarehouseService


class WarehouseUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование склада"
    topic_name = "warehouse_list_page__refetch"
    entity = Warehouse
    entity_service = WarehouseService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "name": CommonInput(label="Наименование"),
                "address": CommonInput(label="Адрес"),
            },
        )

    def _validate(self, payload: dict):
        assert len(payload.get("name") or "") > 0, "Наименование не может быть пустым"
        assert len(payload.get("address") or "") > 0, "Адрес не может быть пустым"
