from typing import Any

from src.infrastructure.models import Invoice, InvoiceItem, StoredType
from src.presentation.components.common import CustomDropdown
from src.presentation.components.widgets import (
    CommonCreateModal,
    NumericInput,
    NumericInputType,
)
from src.services.db import InvoiceItemsService, MaterialService, ProductService


class InvoiceItemsCreateModal(CommonCreateModal):
    modal_title: str = "Новая запись"
    topic_name: str = "invoice_items_list_page__refetch"
    entity = InvoiceItem
    entity_service = InvoiceItemsService
    height = 180

    def __init__(self, invoice: Invoice):
        self.__invoice = invoice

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
                    visible=self.__is_product(),
                ),
                "material_id": CustomDropdown(
                    label="Материал",
                    service=MaterialService(),
                    option_selector="name",
                    expand=True,
                    visible=self.__is_material(),
                ),
            }
        )

    def _complect_fields(self) -> dict[str, Any]:
        fields = super()._complect_fields()
        fields["invoice_id"] = self.__invoice.id
        fields["stored_type"] = self.__invoice.stored_type
        return fields

    def __is_material(self) -> bool:
        return self.__invoice.stored_type == StoredType.MATERIAL

    def __is_product(self) -> bool:
        return self.__invoice.stored_type == StoredType.PRODUCT

    def _validate(self, payload):
        assert payload.get("quantity"), "Количество должно быть указано"
        assert payload.get("quantity") > 0, "Количество должно быть больше нуля"

        if self.__is_material():
            assert payload.get("material_id"), "Материал должен быть указан"

        if self.__is_product():
            assert payload.get("product_id"), "Продукт должен быть указан"
