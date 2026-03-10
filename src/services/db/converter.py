from re import IGNORECASE, compile
from uuid import UUID


class DBConverterService:
    @staticmethod
    def compare_ids(first_id: UUID | str, second_id: UUID | str) -> bool:
        return str(first_id).replace("-", "") == str(second_id).replace("-", "")


def to_uuid(id: str | UUID | None = None) -> UUID:
    if id is None:
        return None

    if is_uuid(id):
        return UUID(id)

    return id


def is_uuid(uuid_string: str) -> bool:
    if not isinstance(uuid_string, str):
        return False

    pattern = compile(
        r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
        IGNORECASE,
    )
    return bool(pattern.match(uuid_string))
