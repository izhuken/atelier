from enum import Enum


class OrderStatus(Enum):
    BACKLOG = "backlog"
    IN_PROGRESS = "in progress"
    COMPLETED = "completed"
