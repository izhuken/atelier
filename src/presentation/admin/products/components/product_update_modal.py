from src.infrastructure.models import Product
from src.presentation.components.common import CommonInput, CustomDropdown
from src.presentation.components.widgets import (
    CommonUpdateModal,
)
from src.services.db import ProductColorService, ProductService, ProductSizeService


class ProductUpdateModal(CommonUpdateModal):
    modal_title = "Редактирование продукта"
    topic_name = "product_list_page__refetch"
    entity = Product
    entity_service = ProductService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "name": CommonInput(label="Наименование"),
                "size_id": CustomDropdown(
                    label="Размер",
                    service=ProductSizeService(),
                    option_selector="value",
                    expand=True,
                ),
                "color_id": CustomDropdown(
                    label="Цвет",
                    service=ProductColorService(),
                    option_selector="value",
                    expand=True,
                ),
            },
        )

    def _validate(self, payload: dict):
        assert len(payload.get("name")) > 0, "Укажите название продукта"
