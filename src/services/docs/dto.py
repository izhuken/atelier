from dataclasses import dataclass


@dataclass
class DateContextDTO:
    day: int
    month: str
    year: str


@dataclass
class ItemContextDTO:
    count: int
    name: str
    quantity: int


@dataclass
class MaterialContextDTO(ItemContextDTO):
    measurement: str


@dataclass
class ProductContextDTO(ItemContextDTO):
    color: str


@dataclass
class BaseContextDTO:
    date: DateContextDTO
    invoice_label: str
    sender_person: str
    recipient_person: str


@dataclass
class MaterialDocContextDTO(BaseContextDTO):
    items: list[MaterialContextDTO]


@dataclass
class ProductDocContextDTO(BaseContextDTO):
    items: list[ProductContextDTO]
