from typing import Literal

from flet import Image, Page, Row, SnackBar, Text

from src.presentation.components.styles import Colors
from src.presentation.lib import assets


def toast(
    page: Page,
    message: str,
    type: Literal["info"] | Literal["success"] | Literal["error"] = "success",
):
    icons = {
        "info": assets("icons/info.svg"),
        "success": assets("icons/success.svg"),
        "error": assets("icons/error.svg"),
    }
    colors = {
        "info": Colors.BLUE_LIGHT,
        "success": Colors.GREEN_LIGHT,
        "error": Colors.RED_LIGHT,
    }

    if not page:
        return

    page.show_dialog(
        SnackBar(
            Row([Image(icons[type]), Text(message, color=Colors.TEXT_DARK)]),
            bgcolor=colors[type],
        )
    )
    page.update()
