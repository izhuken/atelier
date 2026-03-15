from src.presentation.components.widgets import CommonActionsColumn
from src.services.db import InvoiceItemsService

from .content_update_modal import InvoiceItemsUpdateModal


class InvoiceItemsActionsView(CommonActionsColumn):
    service = InvoiceItemsService
    topic_name = "invoice_items_list_page__refetch"
    modal = InvoiceItemsUpdateModal
