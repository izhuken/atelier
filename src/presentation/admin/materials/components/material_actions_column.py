from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import MaterialService

from .material_update_modal import MaterialUpdateModal


class MaterialActionsView(CommonActionsColumn):
    service = MaterialService
    modal = MaterialUpdateModal
    topic_name = "material_list_page__refetch"
