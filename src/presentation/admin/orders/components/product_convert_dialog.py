from flet import AlertDialog, Column, FontWeight, Image, Ref, Row, Text

from src.presentation.components.common import CommonButton, toast
from src.presentation.components.styles import Colors
from src.presentation.lib import assets
from src.repository.exc import FetchError
from src.services.db import OrderProductService, OrderService
from src.services.exc import ProcessingError
from src.services.lib import compress_metric_name


class ConvertDialog(AlertDialog):
    def __init__(self, order_id: int) -> None:
        self.order_id = order_id
        self.__content_ref: Ref[Row] = Ref()

        self.__materials = []
        self.__products = []

        super().__init__(
            title=Text(
                "Изготовление продукции",
                weight=FontWeight.W_600,
                size=32,
                color=Colors.TEXT_DARK,
            ),
            content=Row(
                [],
                spacing=40,
                ref=self.__content_ref,
            ),
            actions=[
                Row(
                    [
                        CommonButton("Изготовить", self.__convert_items, expand=True),
                        CommonButton("Закрыть", self.__close, expand=True),
                    ],
                ),
            ],
            bgcolor=Colors.WHITE,
        )

    def did_mount(self):
        self.page.run_task(self.__fetch_modal_data)

    async def __fetch_modal_data(self):
        _order_product_service = OrderProductService()

        materials_fetch_result = await _order_product_service.fetch_materials(
            self.order_id, records_per_page=10000
        )
        products_fetch_result = await _order_product_service.get_all(
            order_id=self.order_id, records_per_page=10000
        )

        self.__materials = materials_fetch_result.data
        self.__products = products_fetch_result.data

        self.__content_ref.current.controls = [
            Column(
                [
                    Text(
                        f"{m.name} x {m.total_quantity} {compress_metric_name(m.metric_name)}",
                        color=Colors.TEXT_DARK,
                    )
                    for m in self.__materials
                ],
                height=len(self.__materials) * 26,
                auto_scroll=True,
            ),
            Image(assets("icons/arrow_right.svg"), width=24),
            Column(
                [
                    Text(
                        f"{p.product.name} x {p.quantity} шт.",
                        color=Colors.TEXT_DARK,
                    )
                    for p in self.__products
                ],
                height=len(self.__products) * 26,
                auto_scroll=True,
            ),
        ]
        self.__content_ref.current.update()

    async def __convert_items(self):
        order_service = OrderService()

        try:
            await order_service.convert_products(
                self.order_id, self.__products, self.__materials
            )
        except (ProcessingError, FetchError) as e:
            self.__close()
            return toast(self.page, str(e), "error")

        self.__close()
        return toast(self.page, "Успешно!", "success")

    def __close(self):
        self.page.pop_dialog()
