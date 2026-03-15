from flet import AlertDialog, CrossAxisAlignment, MainAxisAlignment, Row

from src.presentation.components.common import toast
from src.presentation.components.styles import Colors
from src.repository.exc import DeleteError
from src.services.db import BaseService

from .actions_button import ActionsButton


class CommonActionsColumn(Row):
    service: BaseService
    modal: AlertDialog | None = None
    topic_name: str
    components: list[str] = ["update", "delete"]

    def __init__(self, payload: dict):
        self.payload = payload

        super().__init__(
            [
                ActionsButton(
                    "icons/edit.svg",
                    Colors.TEXT_DARK,
                    self.update_item,
                    visible="update" in self.components,
                ),
                ActionsButton(
                    "icons/delete.svg",
                    Colors.RED_ACCENT,
                    self.delete_item,
                    visible="delete" in self.components,
                ),
            ],
            spacing=5,
            alignment=MainAxisAlignment.CENTER,
            vertical_alignment=CrossAxisAlignment.CENTER,
        )

    async def update_item(self, *args, **kwargs):
        if not self.modal:
            return

        self.page.show_dialog(self.modal(self.payload))

    async def delete_item(self, *args, **kwargs):
        service = self.service()
        try:
            await service.delete(self.payload.get("id"))
        except DeleteError as e:
            return toast(self.page, str(e), "error")
        toast(self.page, "Запись успешно удалена!")
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")
