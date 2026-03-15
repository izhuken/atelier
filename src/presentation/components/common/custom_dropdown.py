from flet import Dropdown, DropdownOption, Text

from src.presentation.components.styles import Colors
from src.services.db._base_service import BaseService


class CustomDropdown(Dropdown):
    def __init__(
        self,
        label: str,
        service: BaseService,
        option_selector: str,
        option_key_selector: str = "id",
        color=Colors.TEXT_DARK,
        bgcolor=Colors.BACKGROUND,
        value: str | None = None,
        expand: bool | None = None,
        expand_loose: bool | None = None,
        width: int | float | None = None,
        visible: bool = True,
    ):
        self._service = service
        self._option_key_selector = option_key_selector
        self.option_selector = option_selector

        super().__init__(
            label=label,
            value=value,
            color=color,
            bgcolor=bgcolor,
            expand=expand,
            expand_loose=expand_loose,
            width=width,
            visible=visible,
        )

    def did_mount(self):
        self.page.run_task(self.__load_options)

    async def __load_options(self, *args, **kwargs):
        request = await self._service.get_all(records_per_page=10000)

        _options = []

        for option in request.data:
            dict_model = option.to_dict()

            _options.append(
                DropdownOption(
                    key=str(dict_model.get(self._option_key_selector)),
                    text=dict_model.get(self.option_selector),
                    content=Text(
                        dict_model.get(self.option_selector), color=Colors.TEXT_DARK
                    ),
                )
            )

        self.options = _options
        self.update()

    def set_value(self, value: dict | None):
        if not value:
            return

        self.value = str(value)

    def clean_field(self):
        self.value = None
        self.text = None
