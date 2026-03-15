from src.presentation.components.widgets.actions_view import CommonActionsColumn
from src.services.db import ClientService

from .update_modal import ClientUpdateModal


class ActionsView(CommonActionsColumn):
    service = ClientService
    modal = ClientUpdateModal
    topic_name = "client_list_page__refetch"
