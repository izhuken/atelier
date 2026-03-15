from src.infrastructure.models import ProductRates
from src.presentation.components.common import CustomDropdown
from src.presentation.components.widgets import (
    CommonUpdateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import MaterialService, ProductRatesService


class ProductRatesUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование записи"
    topic_name = "rates_list_page__refetch"
    entity = ProductRates
    entity_service = ProductRatesService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "quantity": NumericInput(
                    label="Количество", type=NumericInputType.FLOAT
                ),
                "material_id": CustomDropdown(
                    label="Материал",
                    service=MaterialService(),
                    option_selector="name",
                    expand=True,
                ),
            },
        )

    def _validate(self, payload: dict):
        assert payload.get("quantity"), "Укажите количество"
        assert payload.get("quantity") > 0, "Укажите количество"
        assert payload.get("material_id"), "Укажите материал"
