from flet import Container

from .settings_dropdown import OrderDropdownPicker


class OrderSettingsEditor(Container):
    def __init__(self, payload: dict, *args, **kwargs):
        super().__init__(OrderDropdownPicker(payload))
