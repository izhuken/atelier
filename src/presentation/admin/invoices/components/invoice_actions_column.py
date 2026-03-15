from flet import (
    ButtonStyle,
    Container,
    CrossAxisAlignment,
    FilePicker,
    Image,
    MainAxisAlignment,
    MouseCursor,
    PopupMenuButton,
    PopupMenuItem,
    Row,
    Text,
    border,
    padding,
)

from src.infrastructure.models import StoredType
from src.presentation.components.common import toast
from src.presentation.components.common.action_button import ActionsButton
from src.presentation.components.styles import Colors
from src.presentation.lib import assets
from src.repository.exc import DeleteError
from src.services.db import InvoiceService
from src.services.docs.base_generator import BaseInvoiceGenerator
from src.services.docs.csv import InvoiceCSVGenerator
from src.services.docs.docx import InvoiceDocxGenerator
from src.services.docs.excel import InvoiceExcelGenerator
from src.services.exc import ProcessingError


class InvoiceActionsView(Row):
    service = InvoiceService
    topic_name = "invoice_list_page__refetch"

    def __init__(self, payload: dict):
        self.payload = payload

        super().__init__(
            [
                PopupMenuButton(
                    content=Container(
                        content=Image(
                            assets("icons/download.svg"),
                            width=20,
                            height=20,
                        ),
                        border=border.all(1, Colors.TEXT_DARK),
                        border_radius=5,
                        padding=padding.all(5),
                    ),
                    items=[
                        PopupMenuItem(
                            Text(
                                "Microsoft Word",
                                color=Colors.TEXT_DARK,
                            ),
                            on_click=self.__download_docx_report,
                            mouse_cursor=MouseCursor.CLICK,
                        ),
                        PopupMenuItem(
                            Text(
                                "Microsoft Excel",
                                color=Colors.TEXT_DARK,
                            ),
                            on_click=self.__download_excel_report,
                            mouse_cursor=MouseCursor.CLICK,
                        ),
                        PopupMenuItem(
                            Text(
                                "CSV",
                                color=Colors.TEXT_DARK,
                            ),
                            on_click=self.__download_csv_report,
                            mouse_cursor=MouseCursor.CLICK,
                        ),
                    ],
                    bgcolor=Colors.WHITE,
                    style=ButtonStyle(
                        mouse_cursor=MouseCursor.CLICK,
                    ),
                ),
                ActionsButton("icons/delete.svg", Colors.RED_ACCENT, self.delete_item),
            ],
            alignment=MainAxisAlignment.CENTER,
            vertical_alignment=CrossAxisAlignment.CENTER,
        )

    async def __pick_file(self, *args, **kwargs) -> str:
        file_picker = FilePicker()
        directory = await file_picker.get_directory_path("Выберите папку для отчета")

        if not directory:
            raise ProcessingError("Ошибка! Папка не выбрана!")

        return directory

    async def __download_docx_report(self, *args, **kwargs):
        return await self.__download_report(InvoiceDocxGenerator)

    async def __download_excel_report(self, *args, **kwargs):
        return await self.__download_report(InvoiceExcelGenerator)

    async def __download_csv_report(self, *args, **kwargs):
        return await self.__download_report(InvoiceCSVGenerator)

    async def delete_item(self, *args, **kwargs):
        service = self.service()
        try:
            await service.delete(self.payload.get("id"))
        except DeleteError as e:
            return toast(self.page, str(e), "error")

        toast(self.page, "Запись успешно удалена!")
        self.page.pubsub.send_all_on_topic(self.topic_name, "refresh")

    async def __download_report(self, generator: BaseInvoiceGenerator):
        try:
            directory = await self.__pick_file()
        except ProcessingError as e:
            return toast(self.page, str(e), "error")

        doc_generator = generator()
        stored_type = self.payload.get("stored_type")
        invoice_id = self.payload.get("id")

        if stored_type == StoredType.MATERIAL:
            generation_result = await doc_generator.generate_material_invoice(
                directory, invoice_id
            )
        else:
            generation_result = await doc_generator.generate_product_invoice(
                directory, invoice_id
            )

        if not generation_result:
            return toast(self.page, "Ошибка при генерации документа!", "error")

        return toast(self.page, "Документ успешно сохранен!", "success")
