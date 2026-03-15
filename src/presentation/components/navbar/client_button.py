from typing import Callable

from flet import CupertinoButton, Image, MouseCursor, Row, Text, border_radius, padding

from src.presentation.components.styles import Colors
from src.presentation.lib import assets
from src.services.router.router import Router


def NavButton(title: str, icon: str, route: str, router: Router, on_click: Callable):
    return CupertinoButton(
        content=Row(
            [
                Image(assets(icon), width=14, height=14),
                Text(title, color=Colors.WHITE),
            ]
        ),
        border_radius=border_radius.all(5),
        bgcolor=Colors.BLUE_ACTIVE_DARK if router.is_current_page(route) else None,
        padding=padding.only(left=14),
        on_click=on_click,
        mouse_cursor=MouseCursor.CLICK,
    )
