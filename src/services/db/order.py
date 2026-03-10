from src.infrastructure.models import (
    InvoiceType,
    Order,
    OrderMaterial,
    OrderProduct,
    Storage,
    StorageItem,
    StoredType,
)
from src.repository import (
    InvoiceItemsRepository,
    InvoiceRepository,
    OrderProductRepository,
    OrderRepository,
    StorageRepository,
)
from src.services.exc import ProcessingError

from ._base_service import BaseService
from .converter import to_uuid


class OrderService(BaseService):
    _repository = OrderRepository()

    async def crete_invoices(self, order_id: int) -> bool:
        _invoice_repository = InvoiceRepository()
        _item_repository = InvoiceItemsRepository()
        _order_product_repository = OrderProductRepository()

        order = await self._repository.get_by_condition(id=order_id)
        products = await _order_product_repository.get_all(
            records_per_page=10000, order_id=order_id
        )

        materials = await _order_product_repository.fetch_materials(
            order_id, records_per_page=10000
        )

        incoming_invoice = await _invoice_repository.create(
            {
                "sender_person": None,
                "recipient_person": "Балакирев Я. И.",
                "invoice_type": InvoiceType.INCOMING,
                "stored_type": StoredType.MATERIAL,
                "is_approved": False,
                "approving_date": None,
                "order_id": order.id,
                "recipient_warehouse_id": order.company_warehouse_id,
            }
        )

        material_transfer = await _invoice_repository.create(
            {
                "sender_person": "Балакирев Я. И.",
                "recipient_person": order.contractor.name,
                "invoice_type": InvoiceType.TRANSFER,
                "stored_type": StoredType.MATERIAL,
                "is_approved": False,
                "approving_date": None,
                "order_id": order.id,
                "sender_warehouse_id": order.company_warehouse_id,
                "recipient_warehouse_id": order.contractor_warehouse_id,
            }
        )

        for invoice_id in [incoming_invoice.id, material_transfer.id]:
            for material in materials.data:
                await _item_repository.create(
                    {
                        "stored_type": StoredType.MATERIAL,
                        "quantity": material.total_quantity,
                        "material_id": material.id,
                        "invoice_id": invoice_id,
                    }
                )

        product_transfer = await _invoice_repository.create(
            {
                "sender_person": order.contractor.name,
                "recipient_person": "Балакирев Я. И.",
                "invoice_type": InvoiceType.TRANSFER,
                "stored_type": StoredType.PRODUCT,
                "is_approved": False,
                "approving_date": None,
                "order_id": order.id,
                "sender_warehouse_id": order.contractor_warehouse_id,
                "recipient_warehouse_id": order.company_warehouse_id,
            }
        )

        outgoing_invoice = await _invoice_repository.create(
            {
                "sender_person": "Балакирев Я. И.",
                "recipient_person": order.client.name,
                "invoice_type": InvoiceType.OUTGOING,
                "stored_type": StoredType.PRODUCT,
                "is_approved": False,
                "approving_date": None,
                "order_id": order.id,
                "sender_warehouse_id": order.company_warehouse_id,
            }
        )

        for invoice_id in [product_transfer.id, outgoing_invoice.id]:
            for product in products.data:
                await _item_repository.create(
                    {
                        "stored_type": StoredType.PRODUCT,
                        "quantity": product.quantity,
                        "product_id": product.product_id,
                        "invoice_id": invoice_id,
                    }
                )

        return True

    async def convert_products(
        self,
        order_id: int,
        products: list[OrderProduct],
        materials: list[OrderMaterial],
    ) -> None:
        if len(materials) == 0 or len(products) == 0:
            raise ProcessingError("Данные не загружены")

        order: Order = await self._repository.get_by_condition(id=order_id)

        if not order.company_warehouse_id or not order.contractor_warehouse_id:
            raise ProcessingError("Склады не указаны!")

        storage_repository = StorageRepository()

        contractor_stock_materials = await storage_repository.get_all(
            records_per_page=10000,
            stored_type=StoredType.MATERIAL,
            warehouse_id=to_uuid(order.contractor_warehouse_id),
        )
        contractor_stock_products = await storage_repository.get_all(
            records_per_page=10000,
            stored_type=StoredType.PRODUCT,
            warehouse_id=to_uuid(order.contractor_warehouse_id),
        )

        contractor_material_stock_map: dict[str, Storage] = {
            str(i.material_id): i for i in contractor_stock_materials.data
        }
        contractor_product_stock_map: dict[str, Storage] = {
            str(i.product_id): i for i in contractor_stock_products.data
        }

        materials_to_update = []
        products_to_update = []

        # validation and mapping
        for receipt_material in materials:
            stock_material = contractor_material_stock_map.get(str(receipt_material.id))

            if not stock_material:
                raise ProcessingError(
                    f"Ошибка! На складе подрядчика не хватает материала {receipt_material.name} ({receipt_material.total_quantity})",
                )

            if stock_material.quantity < receipt_material.total_quantity:
                raise ProcessingError(
                    f"Ошибка! На складе подрядчика не хватает материала {receipt_material.name} ({receipt_material.total_quantity - stock_material.quantity})",
                )

            materials_to_update.append(
                StorageItem(
                    id=to_uuid(stock_material.material_id),
                    name=stock_material.material.name,
                    stored_type=StoredType.MATERIAL,
                    quantity=stock_material.quantity - receipt_material.total_quantity,
                    updated=True,
                )
            )

        for product in products:
            stock_product = contractor_product_stock_map.get(str(product.product_id))

            products_to_update.append(
                StorageItem(
                    id=to_uuid(product.product_id),
                    name=product.product.name,
                    quantity=product.quantity
                    if not stock_product
                    else stock_product.quantity + product.quantity,
                    stored_type=StoredType.PRODUCT,
                    updated=True,
                )
            )

        await storage_repository.bulk_quantity_update(
            order.contractor_warehouse_id, materials_to_update
        )
        await storage_repository.bulk_quantity_update(
            order.contractor_warehouse_id, products_to_update
        )
        return True
