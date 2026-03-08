import datetime
from dataclasses import dataclass
from uuid import UUID


@dataclass
class OrderMaterial:
    id: UUID
    name: str
    metric_name: str
    total_quantity: int | float
    created_at: datetime
    updated_at: datetime

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "metric_name": self.metric_name,
            "total_quantity": self.total_quantity,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
