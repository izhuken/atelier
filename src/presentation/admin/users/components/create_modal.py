from src.infrastructure.models import User
from src.presentation.components.common import CommonInput, toast
from src.presentation.components.widgets import CommonCreateModal
from src.repository.exc import CreateError
from src.services.db import UserService


class UserCreateModal(CommonCreateModal):
    modal_title: str = "Новый пользователь"
    topic_name: str = "user_list_page__refetch"
    entity = User
    entity_service = UserService

    def __init__(self):
        super().__init__(
            {
                "username": CommonInput(label="Имя пользователя"),
                "password": CommonInput(label="Пароль"),
            }
        )

    async def submit(self, *args, **kwargs):
        payload = self._complect_fields()

        try:
            assert len(payload.get("username", "")) > 0, "Укажите имя пользователя!"
            assert len(payload.get("password", "")) > 0, "Укажите пароль!"
        except AssertionError as e:
            return toast(self.page, str(e), "error")

        try:
            service = self.entity_service()
            await service.add_user(**payload)
        except CreateError as e:
            return toast(self.page, str(e), "error")

        self.close()
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")
        toast(self.page, "Успешно!", "success")
