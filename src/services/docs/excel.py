from os import path

from xltpl.writerx import BookWriter

from src.presentation.lib import assets

from .base_generator import BaseInvoiceGenerator


class InvoiceExcelGenerator(BaseInvoiceGenerator):
    def save_product_document(self, dir_path: str, context: dict) -> bool:
        try:
            doc = BookWriter(assets("docs/product_invoice_template.xlsx"))
            doc.render_sheet(context)
            doc.save(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.xlsx"
                )
            )
            return True
        except Exception:
            return False

    def save_material_document(self, dir_path: str, context: dict) -> bool:
        try:
            doc = BookWriter(assets("docs/material_invoice_template.xlsx"))
            doc.render_sheet(context)
            doc.save(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.xlsx"
                )
            )
            return True
        except Exception:
            return False
