from src.infrastructure.models import ProductColor
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonUpdateModal,
)
from src.services.db import ProductColorService


class ColorUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование цвета"
    topic_name = "color_list_page__refetch"
    entity = ProductColor
    entity_service = ProductColorService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "value": CommonInput(label="Наименование"),
            },
        )

    def _validate(self, payload: dict):
        assert len(payload.get("value")) > 0, "Укажите название цвета"
