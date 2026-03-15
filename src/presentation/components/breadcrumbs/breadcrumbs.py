from copy import deepcopy

from flet import (
    ButtonStyle,
    Container,
    FilledButton,
    FontWeight,
    Row,
    Text,
    TextDecoration,
    TextStyle,
    margin,
    padding,
)

from src.presentation.components.styles import Colors
from src.services.router import Router

from .breadcrumbs_config import BreadcrumbsConfig


class Breadcrumbs(Container):
    def __init__(self, config: list[BreadcrumbsConfig], router: Router):
        self._components = []

        for i in range(len(config)):
            common_style = TextStyle(
                color=Colors.TEXT_DARK,
                size=12,
                weight=FontWeight.W_600,
                decoration_color=Colors.TEXT_DARK,
            )
            link = Text(
                value=config[i].location, color=Colors.TEXT_DARK, style=common_style
            )

            if config[i].link is not None:
                link = Container(
                    FilledButton(
                        content=config[i].location,
                        on_click=lambda _: router.go(deepcopy(config[i].link)),
                        style=ButtonStyle(
                            color=Colors.TEXT_DARK,
                            padding=padding.all(0),
                            text_style=common_style,
                            bgcolor=Colors.BACKGROUND,
                            shadow_color=Colors.TRANSPARENT,
                            overlay_color=Colors.TRANSPARENT,
                        ),
                    ),
                    padding=padding.all(0),
                    margin=margin.only(top=-10, bottom=-10),
                )

            # if line is last
            if i == len(config) - 1:
                common_style.decoration = TextDecoration.UNDERLINE
                common_style.decoration_thickness = 1
                common_style.decoration_color = Colors.TEXT_DARK
                self._components.append(link)
                break

            self._components.append(link)
            self._components.append(
                Text(value="/", color=Colors.TEXT_DARK, style=common_style)
            )

        super().__init__(
            Row(self._components, spacing=5), margin=margin.only(bottom=-10)
        )
