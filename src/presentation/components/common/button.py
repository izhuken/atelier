from typing import Callable

from flet import (
    CupertinoButton,
    MouseCursor,
    Ref,
    Row,
    Text,
    TextAlign,
    border_radius,
    padding,
)

from src.presentation.components.styles import Colors


class CommonButton(CupertinoButton):
    def __init__(
        self,
        text: str,
        on_click: Callable = lambda x: None,
        disabled: bool = False,
        expand: bool | int | None = None,
        ref: Ref = None,
    ):
        self.__text_ref = Ref[Text]()

        super().__init__(
            content=Row(
                [
                    Text(
                        text,
                        text_align=TextAlign.CENTER,
                        expand=1,
                        color=Colors.WHITE,
                        ref=self.__text_ref,
                    )
                ]
            ),
            on_click=on_click,
            padding=padding.all(16.0),
            border_radius=border_radius.all(5),
            mouse_cursor=MouseCursor.CLICK,
            bgcolor=Colors.BLUE_DARK,
            disabled=disabled,
            expand=expand,
            ref=ref,
        )

    def enable(self):
        if not self.disabled:
            return

        self.disabled = False
        self.__text_ref.current.color = Colors.WHITE
        self.bgcolor = Colors.BLUE_DARK
        self.mouse_cursor = MouseCursor.CLICK
        self.update()
        self.__text_ref.current.update()

    def disable(self):
        if self.disabled:
            return

        self.disabled = True
        self.__text_ref.current.color = Colors.TEXT_DISABLED
        self.bgcolor = Colors.GRAY_DISABLED
        self.mouse_cursor = MouseCursor.FORBIDDEN
        self.update()
        self.__text_ref.current.update()
