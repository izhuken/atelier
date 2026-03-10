from src.infrastructure.models import StoredType


def stored_type_to_human_readable(stored_type: StoredType) -> str:
    if stored_type == StoredType.MATERIAL:
        return "материалы"
    elif stored_type == StoredType.PRODUCT:
        return "продукты"
    return None
