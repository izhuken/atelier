from dataclasses import asdict

from src.repository.exc import FetchError
from src.services.db import InvoiceItemsService, InvoiceService
from src.services.lib import (
    excel_like_formatter,
    invoice_month_to_human_readable,
    invoice_type_to_human_readable,
)
from src.services.lib.invoice import get_invoice_product_title

from .dto import (
    DateContextDTO,
    MaterialContextDTO,
    MaterialDocContextDTO,
    ProductContextDTO,
    ProductDocContextDTO,
)


class BaseInvoiceGenerator:
    def save_product_document(self, dir_path: str, context: dict) -> bool:
        raise NotImplementedError

    def save_material_document(self, dir_path: str, context: dict) -> bool:
        raise NotImplementedError

    async def generate_product_invoice(self, dir_path: str, invoice_id: int) -> bool:
        _invoice_service = InvoiceService()
        _items_service = InvoiceItemsService()

        try:
            invoice = await _invoice_service.get_by_id(invoice_id)
            items = await _items_service.get_all(
                records_per_page=10000, invoice_id=invoice_id
            )
            items = [i.to_dict() for i in items.data]
        except FetchError:
            return False

        context = ProductDocContextDTO(
            sender_person=invoice.sender_person,
            recipient_person=invoice.recipient_person,
            invoice_label=f"{invoice_type_to_human_readable(invoice.invoice_type, title=True).capitalize()} № {str(invoice.id)[:4]} от {invoice.created_at:%d/%m/%y}",
            date=DateContextDTO(
                month=invoice_month_to_human_readable(invoice.created_at.month),
                day=invoice.created_at.day,
                year=invoice.created_at.year,
            ),
            items=[
                ProductContextDTO(
                    count=index + 1,
                    name=get_invoice_product_title(item, no_color=True),
                    quantity=excel_like_formatter(item.get("quantity")),
                    color=item.get("product").get("color").get("value")
                    if item.get("product").get("color")
                    else "-",
                )
                for index, item in enumerate(items)
            ],
        )

        return self.save_product_document(dir_path, asdict(context))

    async def generate_material_invoice(self, dir_path: str, invoice_id: int) -> bool:
        _invoice_service = InvoiceService()
        _items_service = InvoiceItemsService()

        try:
            invoice = await _invoice_service.get_by_id(invoice_id)
            items = await _items_service.get_all(
                records_per_page=10000, invoice_id=invoice_id
            )
            items = [i.to_dict() for i in items.data]
        except FetchError:
            return False

        context = MaterialDocContextDTO(
            sender_person=invoice.sender_person,
            recipient_person=invoice.recipient_person,
            invoice_label=f"{invoice_type_to_human_readable(invoice.invoice_type, title=True).capitalize()} № {str(invoice.id)[:4]} от {invoice.created_at:%d/%m/%y}",
            date=DateContextDTO(
                month=invoice_month_to_human_readable(invoice.created_at.month),
                day=invoice.created_at.day,
                year=invoice.created_at.year,
            ),
            items=[
                MaterialContextDTO(
                    count=index + 1,
                    name=item.get("material").get("name"),
                    quantity=excel_like_formatter(item.get("quantity")),
                    measurement=item.get("material").get("metric").get("name").lower(),
                )
                for index, item in enumerate(items)
            ],
        )

        return self.save_material_document(dir_path, asdict(context))
