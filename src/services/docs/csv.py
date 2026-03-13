from os import path

from jinja2 import Environment, FileSystemLoader

from src.presentation.lib import assets

from .base_generator import BaseInvoiceGenerator


class InvoiceCSVGenerator(BaseInvoiceGenerator):
    def save_product_document(self, dir_path: str, context: dict) -> bool:
        try:
            env = Environment(loader=FileSystemLoader(assets("docs")))
            template = env.get_template("product_invoice_template.csv")
            output = template.render(context)
            with open(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.csv"
                ),
                "w",
                encoding="utf-8",
                newline="",
            ) as f:
                f.write(output)
            return True
        except Exception:
            return False

    def save_material_document(self, dir_path: str, context: dict) -> bool:
        try:
            env = Environment(loader=FileSystemLoader(assets("docs")))
            template = env.get_template("material_invoice_template.csv")
            output = template.render(context)
            with open(
                path.join(
                    dir_path, f"{context.get('invoice_label').replace('/', '.')}.csv"
                ),
                "w",
                encoding="utf-8",
                newline="",
            ) as f:
                f.write(output)
            return True
        except Exception:
            return False
