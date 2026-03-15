from src.infrastructure.models import Client
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonUpdateModal
from src.services.db import ClientService


class ClientUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование клиента"
    topic_name = "client_list_page__refetch"
    entity = Client
    entity_service = ClientService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "name": CommonInput(label="Имя"),
                "email": CommonInput(label="Email"),
                "phone": CommonInput(label="Телефон"),
                "address": CommonInput(label="Фактический адрес"),
            },
        )

    def _validate(self, payload):
        assert len(payload.get("name", "")) > 0, "Имя не может быть пустым!"
