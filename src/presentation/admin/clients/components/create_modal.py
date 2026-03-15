from src.infrastructure.models import Client
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonCreateModal
from src.services.db import ClientService


class ClientCreateModal(CommonCreateModal):
    modal_title: str = "Новый клиент"
    topic_name: str = "client_list_page__refetch"
    entity = Client
    entity_service = ClientService

    def __init__(self):
        super().__init__(
            {
                "name": CommonInput(label="Имя"),
                "address": CommonInput(label="Фактический адрес"),
                "phone": CommonInput(label="Телефон"),
                "email": CommonInput(label="Email"),
            }
        )

    def _validate(self, payload):
        assert len(payload.get("name", "")) > 0, "Имя не может быть пустым!"
