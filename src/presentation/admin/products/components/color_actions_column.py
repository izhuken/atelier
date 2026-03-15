from src.presentation.components.widgets import CommonActionsColumn
from src.services.db import ProductColorService

from .color_update_modal import ColorUpdateModal


class ColorActionsView(CommonActionsColumn):
    service = ProductColorService
    modal = ColorUpdateModal
    topic_name = "color_list_page__refetch"
