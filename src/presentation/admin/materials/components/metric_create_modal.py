from src.infrastructure.models import MaterialMetric
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonCreateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import MaterialMetricService


class MetricCreateModal(CommonCreateModal):
    modal_title: str = "Новая метрика"
    topic_name: str = "metric_list_page__refetch"
    entity = MaterialMetric
    entity_service = MaterialMetricService

    def __init__(self):
        super().__init__(
            {
                "code": NumericInput(label="Код", type=NumericInputType.INT),
                "name": CommonInput(label="Наименование"),
            }
        )

    def _validate(self, payload):
        assert payload.get("code"), "Код должен быть указан"
        assert len(payload.get("name", "")) > 0, "Имя должно быть указано"
