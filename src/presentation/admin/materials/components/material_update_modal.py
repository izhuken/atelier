from src.infrastructure.models import Material
from src.presentation.components.common import CommonInput, CustomDropdown
from src.presentation.components.widgets import (
    CommonUpdateModal,
)
from src.services.db import MaterialService
from src.services.db.material_metric import MaterialMetricService


class MaterialUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование материала"
    topic_name = "material_list_page__refetch"
    entity = Material
    entity_service = MaterialService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "name": CommonInput(label="Наименование"),
                "metric_id": CustomDropdown(
                    label="Метрика",
                    service=MaterialMetricService(),
                    option_selector="name",
                    expand=True,
                ),
            },
        )

    def _validate(self, payload):
        assert len(payload.get("name", "")) > 0, "Имя должно быть указано"
        assert payload.get("metric_id"), "Метрика должна быть выбрана"
