from flet import Column, Container, FilePicker, Text, alignment

from src.presentation.components.common import CommonButton, toast
from src.presentation.components.styles import Colors
from src.services.db import SQLiteDumper
from src.services.router import Router


class SetupPage(Container):
    def __init__(self, router: Router):
        self.router = router

        super().__init__(
            Column(
                [
                    Text("Выберите файл приложения...", color=Colors.TEXT_DARK),
                    CommonButton("Выбрать", self.__init_db),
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
        file_picker = FilePicker()
        backup_files = await file_picker.pick_files(
            "Выберите файл восстановления", allowed_extensions=["db"]
        )

        if len(backup_files) == 0:
            return toast(self.page, "Файл восстановления не выбран!", "error")

        dumper = SQLiteDumper()
        dumper.restore_database(backup_files[0].path)
        toast(self.page, "Восстановление прошло успешно!", "success")
        return self.router.go("/login")
