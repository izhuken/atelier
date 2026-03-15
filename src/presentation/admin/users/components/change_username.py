from src.infrastructure.models import User
from src.presentation.components.common import CommonInput, toast
from src.presentation.components.widgets import CommonUpdateModal
from src.repository.exc import UpdateError
from src.services.db import UserService


class UsernameUpdateModal(CommonUpdateModal):
    modal_title: str = "Обновление имени"
    topic_name: str = "user_list_page__refetch"
    entity = User
    entity_service = UserService

    def __init__(self, payload: dict):
        super().__init__(
            payload,
            {
                "username": CommonInput(label="Имя пользователя"),
            },
        )

    async def submit(self, *args, **kwargs):
        payload = self._complect_fields()
        service = self.entity_service()

        try:
            assert len(payload.get("username", "")) > 0
        except AssertionError:
            return toast(self.page, "Пароль не указан!", "error")

        try:
            await service.update_username(
                self.payload.get("id"), payload.get("username")
            )
        except (UpdateError, ValueError) as e:
            return toast(self.page, str(e), "error")

        self.close()
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")
        toast(self.page, "Успешно!", "success")
