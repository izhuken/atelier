from src.presentation.components.widgets import CommonActionsColumn
from src.services.db import ProductSizeService

from .size_update_modal import SizeUpdateModal


class SizeActionsView(CommonActionsColumn):
    service = ProductSizeService
    modal = SizeUpdateModal
    topic_name = "size_list_page__refetch"
