from dataclasses import dataclass, field
from uuid import UUID

from .stored_type import StoredType


@dataclass
class StorageItem:
    id: UUID
    name: str
    quantity: int | float
    stored_type: StoredType
    material_id: UUID | None = field(default=None)
    product_id: UUID | None = field(default=None)
    updated: bool = field(default=False)
