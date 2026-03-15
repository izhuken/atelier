from src.infrastructure.models import InvoiceItem
from src.presentation.components.widgets import (
    CommonUpdateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import InvoiceItemsService


class InvoiceItemsUpdateModal(CommonUpdateModal):
    modal_title: str = "Обновление записи"
    topic_name: str = "invoice_items_list_page__refetch"
    entity = InvoiceItem
    entity_service = InvoiceItemsService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "quantity": NumericInput(
                    label="Количество", type=NumericInputType.FLOAT
                ),
            },
        )

    def _validate(self, payload):
        assert payload.get("quantity"), "Количество должно быть указано"
        assert payload.get("quantity") > 0, "Количество должно быть больше нуля"
