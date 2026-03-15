from flet import (
    ButtonStyle,
    CircleAvatar,
    Column,
    Container,
    Divider,
    FilePicker,
    Image,
    MouseCursor,
    PopupMenuButton,
    PopupMenuItem,
    Ref,
    Row,
    Text,
    padding,
)

from src.presentation.components.common import Spacer, toast
from src.presentation.components.styles import Colors
from src.presentation.lib import assets, cache
from src.services.db import SQLiteDumper, UserService

FOOTER_CACHE = cache()


class NavFooter(Column):
    def __init__(self):
        self.__username_ref = Ref[Text]()
        self.__avatar_ref = Ref[Text]()

        try:
            self._username = FOOTER_CACHE.get("username")
        except Exception:
            self._username = ""

        super().__init__(
            controls=[
                Divider(color=Colors.WHITE, thickness=1, height=1),
                Container(
                    Row(
                        [
                            CircleAvatar(
                                content=Text(
                                    "?",
                                    color=Colors.TEXT_DARK,
                                    ref=self.__avatar_ref,
                                ),
                                bgcolor=Colors.WHITE,
                            ),
                            Text(
                                self._username,
                                color=Colors.WHITE,
                                ref=self.__username_ref,
                            ),
                            Spacer(),
                            PopupMenuButton(
                                Image(
                                    assets("icons/settings.svg"),
                                    width=24,
                                    height=24,
                                ),
                                items=[
                                    PopupMenuItem(
                                        Text(
                                            "Выгрузить данные",
                                            color=Colors.TEXT_DARK,
                                        ),
                                        on_click=self.__pick_backup_directory,
                                        mouse_cursor=MouseCursor.CLICK,
                                    ),
                                    PopupMenuItem(
                                        Text(
                                            "Восстановление данных",
                                            color=Colors.TEXT_DARK,
                                        ),
                                        on_click=self.__pick_restore_file,
                                        mouse_cursor=MouseCursor.CLICK,
                                    ),
                                ],
                                bgcolor=Colors.WHITE,
                                style=ButtonStyle(mouse_cursor=MouseCursor.CLICK),
                            ),
                        ]
                    ),
                    padding=padding.all(10),
                ),
            ]
        )

    def did_mount(self):
        self.page.run_task(self.__fetch_current_user)

    async def __pick_backup_directory(self, *args, **kwargs):
        file_picker = FilePicker()
        directory = await file_picker.get_directory_path("Выберите папку для экспорта")

        if not directory:
            return toast(self.page, "Папка не выбрана!", "error")

        dumper = SQLiteDumper()
        dumper.dumps_db(directory)
        return toast(self.page, "База данных успешно сохранена!", "success")

    async def __pick_restore_file(self, *args, **kwargs):
        file_picker = FilePicker()
        backup_files = await file_picker.pick_files(
            "Выберите файл восстановления", allowed_extensions=["db"]
        )

        if len(backup_files) == 0:
            return toast(self.page, "Файл восстановления не выбран!", "error")

        dumper = SQLiteDumper()
        dumper.restore_database(backup_files[0].path)
        self.page.go("/login")
        return toast(self.page, "Восстановление прошло успешно!", "success")

    async def __fetch_current_user(self):
        try:
            user_service = UserService()
            user = await user_service.fetch_current()
            self._username = user.username
            self.__username_ref.current.value = user.username
            self.__avatar_ref.current.value = user.username[0]
            self.__username_ref.current.update()
            self.__avatar_ref.current.update()
            FOOTER_CACHE.set("username", user.username)
        except Exception:
            pass
