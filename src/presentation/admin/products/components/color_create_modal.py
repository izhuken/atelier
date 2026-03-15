from src.infrastructure.models import ProductColor
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonCreateModal,
)
from src.services.db import ProductColorService


class ColorCreateModal(CommonCreateModal):
    modal_title: str = "Новый цвет"
    topic_name: str = "color_list_page__refetch"
    entity = ProductColor
    entity_service = ProductColorService

    def __init__(self):
        super().__init__(
            {
                "value": CommonInput(label="Наименование"),
            }
        )

    def _validate(self, payload: dict):
        assert len(payload.get("value")) > 0, "Укажите название цвета"
