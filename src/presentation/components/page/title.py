from flet import Container, FontWeight, Ref, Text, margin

from src.presentation.components.styles import Colors


class PageTitle(Container):
    def __init__(self, title: str, ref: Ref[Text] | None = None):
        super().__init__(
            Text(
                title,
                size=32,
                weight=FontWeight.W_600,
                color=Colors.TEXT_DARK,
                ref=ref,
            ),
            margin=margin.only(bottom=5),
        )
