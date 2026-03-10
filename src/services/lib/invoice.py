from src.infrastructure.models import InvoiceType


def invoice_type_to_human_readable(
    invoice_type: InvoiceType, title: bool = False
) -> str:
    if invoice_type == InvoiceType.INCOMING:
        return "приходная" if not title else "приходная накладная"
    elif invoice_type == InvoiceType.OUTGOING:
        return "списание" if not title else "накладная списания"
    elif invoice_type == InvoiceType.TRANSFER:
        return "передача" if not title else "накладная передачи"
    return None


def invoice_month_to_human_readable(month: str) -> str:
    match month:
        case 1:
            return "января"
        case 2:
            return "февраля"
        case 3:
            return "марта"
        case 4:
            return "апреля"
        case 5:
            return "мая"
        case 6:
            return "июня"
        case 7:
            return "июля"
        case 8:
            return "августа"
        case 9:
            return "сентября"
        case 10:
            return "октября"
        case 11:
            return "ноября"
        case 12:
            return "декабря"


def get_invoice_product_title(product: dict, no_color: bool = False):
    title = f"{product.get('product').get('name')}".capitalize()

    if product.get("product").get("size"):
        title += f", {product.get('product').get('size').get('value')}".lower()

    if product.get("product").get("color") and not no_color:
        title += f" ({product.get('product').get('color').get('value')})".lower()

    return title
