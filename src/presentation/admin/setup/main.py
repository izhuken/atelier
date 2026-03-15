from flet import Column, Container, ProgressBar, Text, alignment

from src.presentation.components.styles import Colors
from src.services.db import InitDBService
from src.services.router import Router


class SetupPage(Container):
    def __init__(self, router: Router):
        self.router = router

        super().__init__(
            Column(
                [
                    Text("Проводим настройку приложения...", color=Colors.TEXT_DARK),
                    ProgressBar(
                        width=400, color=Colors.BLUE_DARK, bgcolor=Colors.BACKGROUND
                    ),
                ],
                height=200,
                width=400,
                expand=False,
            ),
            expand=True,
            alignment=alignment.Alignment.CENTER,
        )

    def did_mount(self):
        self.page.run_task(self.__init_db)

    async def __init_db(self):
        _service = InitDBService()
        _service.create_db()
        _service.migrate()
        return self.router.go("/login")
