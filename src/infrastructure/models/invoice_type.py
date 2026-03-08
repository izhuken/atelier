from enum import Enum


class InvoiceType(Enum):
    INCOMING = "incoming"
    TRANSFER = "transfer"
    OUTGOING = "outgoing"
