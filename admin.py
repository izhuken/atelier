import warnings

from flet import Page, run

from src.config.config import Config
from src.presentation.admin import (
    ClientsPage,
    ColorsPage,
    ContractorsPage,
    InvoiceItemsPage,
    InvoiceSettingsPage,
    InvoicesPage,
    LoginPage,
    MaterialsPage,
    MetricsPage,
    OrderDocumentsPage,
    OrderMaterialsPage,
    OrderProductsPage,
    OrderSettingsPage,
    OrdersPage,
    ProductsPage,
    ProductsRatesPage,
    SetupPage,
    SizesPage,
    UsersPage,
    WarehouseMaterialsPage,
    WarehouseProductsPage,
    WarehousesPage,
)
from src.presentation.components.styles import Colors
from src.presentation.lib import assets
from src.services.router import app_router


async def main(page: Page):
    warnings.filterwarnings("ignore", category=DeprecationWarning)

    page.title = "Учет материалов"
    page.window.icon = assets("icons/favicon.ico")
    page.padding = 0
    page.bgcolor = Colors.BACKGROUND
    page.expand = 1
    page.window.maximized = True

    Config.create("as-admin")

    app_router.set_routes(
        {
            "/setup": SetupPage,
            "/login": LoginPage,
            # order section
            "/orders": OrdersPage,
            "/orders/:order_id/settings": OrderSettingsPage,
            "/orders/:order_id/products": OrderProductsPage,
            "/orders/:order_id/documents": OrderDocumentsPage,
            "/orders/:order_id/materials": OrderMaterialsPage,
            # invoice  section
            "/invoices": InvoicesPage,
            "/invoices/:invoice_id/settings": InvoiceSettingsPage,
            "/invoices/:invoice_id/content": InvoiceItemsPage,
            # client section
            "/clients": ClientsPage,
            # contractor section
            "/contractors": ContractorsPage,
            # product section
            "/products": ProductsPage,
            "/products/sizes": SizesPage,
            "/products/colors": ColorsPage,
            "/products/:product_id/rates": ProductsRatesPage,
            # materials section
            "/materials": MaterialsPage,
            "/materials/metrics": MetricsPage,
            # warehouses section
            "/warehouses": WarehousesPage,
            "/warehouses/:warehouse_id/materials": WarehouseMaterialsPage,
            "/warehouses/:warehouse_id/products": WarehouseProductsPage,
            # # users section
            "/users": UsersPage,
        }
    )

    app_router.page = page
    page.on_route_change = app_router.route_change
    page.add(app_router.body)
    app_router.go("/setup")


run(main, name="Учет материалов", assets_dir="src/presentation/assets")
