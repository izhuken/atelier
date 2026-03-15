from src.infrastructure.models import ProductSize
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonCreateModal,
)
from src.services.db import ProductSizeService


class SizeCreateModal(CommonCreateModal):
    modal_title: str = "Новый размер"
    topic_name: str = "size_list_page__refetch"
    entity = ProductSize
    entity_service = ProductSizeService

    def __init__(self):
        super().__init__(
            {
                "value": CommonInput(label="Наименование"),
                "height": CommonInput(label="Рост"),
            }
        )

    def _validate(self, payload: dict):
        assert len(payload.get("value")) > 0, "Укажите название размера"
        assert len(payload.get("height")) > 0, "Укажите рост"
