from src.presentation.components.widgets import CommonActionsColumn
from src.services.db import InvoiceItemsService

from .product_update_modal import OrderProductUpdateModal


class OrderProductActionsView(CommonActionsColumn):
    service = InvoiceItemsService
    topic_name = "invoice_items_list_page__refetch"
    modal = OrderProductUpdateModal
