from typing import Any

from src.infrastructure.models import OrderProduct
from src.presentation.components.common import CustomDropdown
from src.presentation.components.widgets import (
    CommonCreateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import (
    OrderProductService,
    ProductService,
)


class OrderProductCreateModal(CommonCreateModal):
    modal_title: str = "Новая запись"
    topic_name: str = "order_products_list_page__refetch"
    entity = OrderProduct
    entity_service = OrderProductService

    def __init__(self, order_id: int):
        self.__order_id = order_id

        super().__init__(
            {
                "quantity": NumericInput(
                    label="Количество", type=NumericInputType.FLOAT
                ),
                "product_id": CustomDropdown(
                    label="Товар",
                    service=ProductService(),
                    option_selector="name",
                    expand=True,
                ),
            }
        )

    def _complect_fields(self) -> dict[str, Any]:
        fields = super()._complect_fields()
        fields["order_id"] = self.__order_id
        return fields

    def _validate(self, payload: dict):
        assert payload.get("quantity"), "Количество не может быть пустым"
        assert payload.get("quantity") > 0, "Количество должно быть больше 0"
        assert payload.get("product_id"), "Товар не может быть пустым"
