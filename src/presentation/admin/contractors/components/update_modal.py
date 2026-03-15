from src.infrastructure.models import Contractor
from src.presentation.components.common import CommonInput
from src.presentation.components.widgets import CommonUpdateModal
from src.services.db import ContractorService


class ContractorUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование подрядчика"
    topic_name = "contractor_list_page__refetch"
    entity = Contractor
    entity_service = ContractorService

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
