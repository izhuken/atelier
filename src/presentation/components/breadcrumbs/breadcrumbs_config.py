from dataclasses import dataclass


@dataclass
class BreadcrumbsConfig:
    location: str = ""
    link: str | None = None
