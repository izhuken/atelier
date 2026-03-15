from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import ContractorService

from .update_modal import ContractorUpdateModal


class ActionsView(CommonActionsColumn):
    service = ContractorService
    modal = ContractorUpdateModal
    topic_name = "contractor_list_page__refetch"
