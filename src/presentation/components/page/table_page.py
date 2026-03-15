from flet import Column, Container, Row, padding

from src.presentation.components.breadcrumbs import Breadcrumbs, BreadcrumbsConfig
from src.presentation.components.navbar import NavBar
from src.services.router.router import Router

from .title import PageTitle


class TablePage(Row):
    def __init__(
        self,
        title: str,
        router: Router,
        content: list[Container] = [],
        breadcrumbs: list[BreadcrumbsConfig] = [],
    ):
        self.router = router

        super().__init__(
            [
                NavBar(self.router),
                Container(
                    Column(
                        [
                            Breadcrumbs(breadcrumbs, self.router),
                            PageTitle(title),
                            *content,
                        ],
                    ),
                    expand=True,
                    padding=padding.only(left=20, right=20, top=20, bottom=20),
                ),
            ],
            spacing=0,
        )
