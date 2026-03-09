from dataclasses import dataclass


@dataclass
class Paginated[T]:
    data: list[T]
    current_page: int
    total_pages: int
    records_count: int
    has_next: bool
    has_previous: bool
