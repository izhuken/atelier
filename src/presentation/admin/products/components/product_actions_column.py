from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import ProductService

from .product_update_modal import ProductUpdateModal


class ProductActionsView(CommonActionsColumn):
    service = ProductService
    modal = ProductUpdateModal
    topic_name = "product_list_page__refetch"
