from flet import (
    Column,
    Container,
    FontWeight,
    Ref,
    Text,
    TextField,
    alignment,
)

from src.presentation.components.common import CommonButton, CommonInput, toast
from src.presentation.components.styles import Colors
from src.repository.exc import FetchError
from src.services.db import OrderService, UserService
from src.services.exc import ProcessingError
from src.services.router import Router


class LoginPage(Container):
    def __init__(self, router: Router):
        self.router = router
        self.__password_field_ref = Ref[TextField]()
        super().__init__(
            Column(
                [
                    Text(
                        "Вход",
                        color=Colors.TEXT_DARK,
                        size=32,
                        weight=FontWeight.W_600,
                    ),
                    Text(
                        "Войдите в систему, чтобы приступить к работе",
                        color=Colors.TEXT_DARK,
                        weight=FontWeight.W_400,
                        size=16,
                    ),
                    CommonInput(
                        label="Пароль",
                        password=True,
                        ref=self.__password_field_ref,
                    ),
                    CommonButton("Войти", self.__authenticate),
                ],
                width=480,
                height=250,
                alignment=alignment.Alignment.CENTER,
                expand=False,
            ),
            alignment=alignment.Alignment.CENTER,
            expand=True,
        )

    async def __authenticate(self):
        try:
            auth_service = UserService()
            user = await auth_service.authenticate(
                self.__password_field_ref.current.value
            )

            if not user:
                raise ProcessingError("Ошибка! Пароль введен неверно!")

        except (ProcessingError, FetchError) as e:
            return toast(self.page, e.message, "error")

        _order_service = OrderService()
        all_orders = await _order_service.get_all()

        if len(all_orders.data) != 1:
            return toast(
                self.page, "Ошибка конфигурации, обратитесь к администратору!", "error"
            )

        toast(self.page, "Успешно!", "success")
        return self.router.go(f"/orders/{all_orders.data[0].id}/settings")
