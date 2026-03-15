from src.presentation.components.widgets import CommonActionsColumn
from src.services.db import ProductRatesService

from .rates_update_modal import ProductRatesUpdateModal


class ProductRatesActionsView(CommonActionsColumn):
    service = ProductRatesService
    modal = ProductRatesUpdateModal
    topic_name = "rates_list_page__refetch"
