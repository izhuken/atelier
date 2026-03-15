from flet import (
    CircleAvatar,
    Column,
    Container,
    Divider,
    Ref,
    Row,
    Text,
    padding,
)

from src.presentation.components.common import Spacer
from src.presentation.components.styles import Colors
from src.presentation.lib import cache
from src.services.db import UserService

FOOTER_CACHE = cache()


class ClientNavFooter(Column):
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
                        ]
                    ),
                    padding=padding.all(10),
                ),
            ]
        )

    def did_mount(self):
        self.page.run_task(self.__fetch_current_user)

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
