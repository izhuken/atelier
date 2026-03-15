from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import MaterialMetricService

from .metric_update_modal import MetricUpdateModal


class MetricActionsView(CommonActionsColumn):
    service = MaterialMetricService
    modal = MetricUpdateModal
    topic_name = "metric_list_page__refetch"
