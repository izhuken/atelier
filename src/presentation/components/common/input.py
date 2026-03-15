from flet import Ref, TextField

from src.presentation.components.styles import Colors


class CommonInput(TextField):
    def __init__(self, label: str, password: bool = False, ref: Ref[TextField] = None):
        super().__init__(
            label=label,
            color=Colors.TEXT_DARK,
            expand=True,
            expand_loose=True,
            password=password,
            ref=ref,
        )

    def clean_field(self):
        self.value = None
        self.update()
