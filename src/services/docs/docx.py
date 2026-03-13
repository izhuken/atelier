from os import path

from docxtpl import DocxTemplate

from src.presentation.lib import assets

from .base_generator import BaseInvoiceGenerator


class InvoiceDocxGenerator(BaseInvoiceGenerator):
    def save_product_document(self, dir_path: str, context: dict) -> bool:
        try:
            doc = DocxTemplate(assets("docs/product_invoice_template.docx"))
            doc.render(context)
            doc.save(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.docx"
                )
            )
            return True
        except Exception:
            return False

    def save_material_document(self, dir_path: str, context: dict) -> bool:
        try:
            doc = DocxTemplate(assets("docs/material_invoice_template.docx"))
            doc.render(context)
            doc.save(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.docx"
                )
            )
            return True
        except Exception:
            return False
