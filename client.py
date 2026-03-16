import warnings

from flet import Page, run

from src.config import Config
from src.presentation.client import (
    LoginPage,
    OrderProductsPage,
    OrderSettingsPage,
    ProductsRatesPage,
    SetupPage,
    WarehouseMaterialsPage,
    WarehouseProductsPage,
)
from src.presentation.components.styles import Colors
from src.presentation.lib import assets
from src.services.router import app_router


async def main(page: Page):
    warnings.filterwarnings("ignore", category=DeprecationWarning)

    page.title = "ЛК Подрядчика"
    page.window.icon = assets("icons/favicon.ico")
    page.padding = 0
    page.bgcolor = Colors.BACKGROUND
    page.expand = 1
    page.window.maximized = True

    Config.create("as-client")

    app_router.set_routes(
        {
            "/setup": SetupPage,
            "/login": LoginPage,
            # order section
            "/orders/:order_id/settings": OrderSettingsPage,
            "/orders/:order_id/products": OrderProductsPage,
            "/orders/:order_id/products/:product_id/rates": ProductsRatesPage,
            # stocks section
            "/warehouses/:warehouse_id/materials": WarehouseMaterialsPage,
            "/warehouses/:warehouse_id/products": WarehouseProductsPage,
        }
    )

    app_router.page = page
    page.on_route_change = app_router.route_change
    page.add(app_router.body)
    app_router.go("/setup")


run(main, name="ЛК Подрядчика", assets_dir="assets")
