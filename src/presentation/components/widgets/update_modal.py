from typing import Any
from uuid import UUID

from flet import (
    AlertDialog,
    Alignment,
    ButtonStyle,
    Column,
    FontWeight,
    MouseCursor,
    Text,
    TextButton,
)

from src.infrastructure.database import Base
from src.presentation.components.common import (
    CommonButton,
    CommonInput,
    CustomDropdown,
    toast,
)
from src.presentation.components.styles import Colors
from src.repository.exc import UpdateError
from src.services.db import BaseService, is_uuid


class CommonUpdateModal(AlertDialog):
    modal_title: str
    topic_name: str
    entity: Base
    entity_service: BaseService
    height: int | float | None = None

    def __init__(self, payload: dict, fields: dict[str, CommonInput]) -> None:
        self.payload = payload
        self.fields = fields

        super().__init__(
            title=Text(
                self.modal_title,
                weight=FontWeight.W_600,
                size=32,
                color=Colors.TEXT_DARK,
            ),
            content=Column(
                [field for field in self.fields.values()]
                + [CommonButton("Сохранить", self.submit)],
                height=self.height if self.height else len(self.fields) * 60 + 60,
                alignment=Alignment.CENTER,
            ),
            actions=[
                TextButton(
                    "Закрыть",
                    on_click=self.close,
                    style=ButtonStyle(mouse_cursor=MouseCursor.CLICK),
                ),
            ],
            bgcolor=Colors.BACKGROUND,
            actions_alignment=Alignment.CENTER,
        )

        for field_name, field_value in self.fields.items():
            if isinstance(field_value, CustomDropdown):
                field_value.set_value(self.payload.get(field_name))
                continue

            field_value.value = self.payload.get(field_name)

    async def submit(self, *args, **kwargs):
        payload = self._complect_fields()

        try:
            self._validate(payload)
        except (ValueError, AssertionError) as e:
            return toast(self.page, str(e), "error")

        try:
            service = self.entity_service()
            await service.update(self.payload.get("id"), payload)
        except (UpdateError, ValueError) as e:
            return toast(self.page, str(e), "error")

        self.close()
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")
        toast(self.page, "Успешно!", "success")

    def close(self, *args, **kwargs):
        for field in self.fields.values():
            field.clean_field()

        self.open = False
        self.page.update()

    def _complect_fields(self) -> dict[str, Any]:
        payload = {}

        for field_name, field_value in self.fields.items():
            if is_uuid(str(field_value.value)):
                payload[field_name] = UUID(field_value.value)
                continue

            payload[field_name] = field_value.value

        return payload

    def _validate(self, payload: dict[str, Any]):
        return
