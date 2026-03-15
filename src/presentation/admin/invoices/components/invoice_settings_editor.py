from flet import Container, TextField, border

from src.presentation.components.styles import Colors

from .invoice_dropdown import InvoiceDropdownPicker


class InvoiceSettingsEditor(Container):
    def __init__(self, payload: dict, *args, **kwargs):
        if (
            payload.get("label") == "sender_person"
            or payload.get("label") == "recipient_person"
        ):
            super().__init__(
                TextField(
                    hint_text=payload.get("name"),
                    value=payload.get("value"),
                    expand=True,
                    border=border.all(0),
                    border_color="transparent",
                    color=Colors.TEXT_DARK,
                    bgcolor="white",
                    width=1000,
                    ref=payload.get("ref"),
                )
            )
        else:
            super().__init__(InvoiceDropdownPicker(payload))
