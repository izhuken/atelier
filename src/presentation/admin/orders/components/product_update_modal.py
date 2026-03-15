from src.infrastructure.models import OrderProduct
from src.presentation.components.widgets import (
    CommonUpdateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import OrderProductService


class OrderProductUpdateModal(CommonUpdateModal):
    modal_title: str = "Обновление записи"
    topic_name: str = "order_products_list_page__refetch"
    entity = OrderProduct
    entity_service = OrderProductService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "quantity": NumericInput(
                    label="Количество", type=NumericInputType.FLOAT
                ),
            },
        )

    def _validate(self, payload: dict):
        assert payload.get("quantity"), "Количество не может быть пустым"
        assert payload.get("quantity") > 0, "Количество должно быть больше 0"
