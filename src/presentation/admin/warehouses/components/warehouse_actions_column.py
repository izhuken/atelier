from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import WarehouseService

from .warehouse_update_modal import WarehouseUpdateModal


class WarehouseActionsView(CommonActionsColumn):
    service = WarehouseService
    modal = WarehouseUpdateModal
    topic_name = "warehouse_list_page__refetch"
