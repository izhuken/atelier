from typing import Any
from uuid import UUID

from src.infrastructure.models import ProductRates
from src.presentation.components.common import CustomDropdown
from src.presentation.components.widgets import (
    CommonCreateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import MaterialService, ProductRatesService


class ProductRatesCreateModal(CommonCreateModal):
    modal_title: str = "Новая запись"
    topic_name: str = "rates_list_page__refetch"
    entity = ProductRates
    entity_service = ProductRatesService

    def __init__(self, product_id: UUID):
        self.__product_id = product_id
        super().__init__(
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
            }
        )

    def _complect_fields(self) -> dict[str, Any]:
        fields = super()._complect_fields()
        fields["product_id"] = self.__product_id
        return fields

    def _validate(self, payload: dict):
        assert payload.get("quantity"), "Укажите количество"
        assert payload.get("quantity") > 0, "Укажите количество"
        assert payload.get("material_id"), "Укажите материал"
