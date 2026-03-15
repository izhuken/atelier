from src.infrastructure.models import ProductSize
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonUpdateModal,
)
from src.services.db import ProductSizeService


class SizeUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование размера"
    topic_name = "size_list_page__refetch"
    entity = ProductSize
    entity_service = ProductSizeService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "value": CommonInput(label="Наименование"),
                "height": CommonInput(label="Рост"),
            },
        )

    def _validate(self, payload: dict):
        assert len(payload.get("value")) > 0, "Укажите название размера"
        assert len(payload.get("height")) > 0, "Укажите рост"
