from src.infrastructure.models import MaterialMetric
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import (
    CommonUpdateModal,
)
from src.services.db import MaterialMetricService


class MetricUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование метрики"
    topic_name = "metric_list_page__refetch"
    entity = MaterialMetric
    entity_service = MaterialMetricService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "name": CommonInput(label="Наименование"),
            },
        )

    def _validate(self, payload):
        assert len(payload.get("name", "")) > 0, "Имя должно быть указано"
