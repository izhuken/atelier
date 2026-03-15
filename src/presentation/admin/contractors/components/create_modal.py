from src.infrastructure.models import Contractor
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonCreateModal
from src.services.db import ContractorService


class ContractorCreateModal(CommonCreateModal):
    modal_title: str = "Новый подрядчик"
    topic_name: str = "contractor_list_page__refetch"
    entity = Contractor
    entity_service = ContractorService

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
