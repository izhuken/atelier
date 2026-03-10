from copy import deepcopy
from uuid import UUID

from src.infrastructure.models import Invoice, InvoiceSnapshot, StorageItem
from src.repository import StorageRepository

from .converter import to_uuid


class InvoiceMapperService:
    async def generate_storage_from_diff(
        self,
        invoice: Invoice,
        diff_map: dict[UUID, StorageItem],
        warehouse_id: UUID,
    ):
        storage_map = self.generate_map(await self.fetch_warehouse_items(warehouse_id))

        for diff_key, diff_value in diff_map.items():
            # skip if diff is 0
            if diff_value.quantity == 0:
                continue

            # create dto if not item in storage and diff is positive
            if diff_key not in storage_map and diff_value.quantity > 0:
                storage_map[diff_key] = StorageItem(
                    id=diff_key,
                    name=diff_value.name,
                    quantity=diff_value.quantity,
                    stored_type=invoice.stored_type,
                    material_id=diff_value.material_id,
                    product_id=diff_value.product_id,
                    updated=True,
                )
                continue

            if diff_key not in storage_map and diff_value.quantity < 0:
                raise ValueError(
                    f"Ошибка! На складе отсутствует {diff_value.name} (требуется {abs(diff_value.quantity)})"
                )

            if (
                storage_map[diff_key].quantity < abs(diff_value.quantity)
                and diff_value.quantity < 0
            ):
                raise ValueError(
                    f"Ошибка! На складе недостаточно {diff_value.name}. Требуется {diff_value.quantity}, есть {storage_map[diff_key].quantity}"
                )

            storage_map[diff_key].quantity += diff_value.quantity
            storage_map[diff_key].updated = True

        return storage_map

    def calculate_difference(
        self,
        invoice: Invoice,
        snapshot: InvoiceSnapshot | None = None,
    ) -> dict[UUID, StorageItem]:
        difference = {}
        snapshot_map = {}
        invoice_map = self.generate_map(
            StorageItem(
                id=i.get("item").get("id"),
                name=i.get("item").get("name"),
                quantity=i.get("quantity"),
                stored_type=invoice.stored_type,
                material_id=i.get("material_id"),
                product_id=i.get("product_id"),
            )
            for i in invoice.items
        )

        if snapshot:
            snapshot_map = self.generate_map(
                StorageItem(
                    id=i.get("id"),
                    name=i.get("name"),
                    quantity=i.get("quantity"),
                    material_id=i.get("material_id"),
                    product_id=i.get("product_id"),
                    stored_type=invoice.stored_type,
                )
                for i in snapshot.items
            )

        item_ids = set(invoice_map.keys()).union(set(snapshot_map.keys()))

        for item_id in item_ids:
            # if item in snapshot and invoice
            if item_id in invoice_map and item_id in snapshot_map:
                if invoice_map[item_id].quantity == snapshot_map[item_id].quantity:
                    # if invoice and snapshot item is equals
                    continue

                # if invoice item != snapshot item
                difference[item_id] = StorageItem(
                    id=item_id,
                    name=invoice_map[item_id].name,
                    quantity=invoice_map[item_id].quantity
                    - snapshot_map[item_id].quantity,
                    stored_type=invoice.stored_type,
                    material_id=invoice_map[item_id].material_id,
                    product_id=invoice_map[item_id].product_id,
                    updated=True,
                )
                continue

            # if item removed
            if item_id in snapshot_map and item_id not in invoice_map:
                difference[item_id] = StorageItem(
                    id=item_id,
                    name=snapshot_map[item_id].name,
                    quantity=snapshot_map[item_id].quantity * -1,
                    stored_type=invoice.stored_type,
                    material_id=snapshot_map[item_id].material_id,
                    product_id=snapshot_map[item_id].product_id,
                    updated=True,
                )
                continue

            # if item added
            if item_id in invoice_map and item_id not in snapshot_map:
                difference[item_id] = StorageItem(
                    id=item_id,
                    name=invoice_map[item_id].name,
                    quantity=invoice_map[item_id].quantity,
                    stored_type=invoice.stored_type,
                    material_id=invoice_map[item_id].material_id,
                    product_id=invoice_map[item_id].product_id,
                    updated=True,
                )
                continue

        return difference

    def revert_map(
        self, storage_map: dict[UUID, StorageItem]
    ) -> dict[UUID, StorageItem]:
        storage_map = deepcopy(storage_map)

        for value in storage_map.values():
            value.quantity *= -1
            value.updated = True

        return storage_map

    async def fetch_warehouse_items(self, warehouse_id: UUID) -> list[StorageItem]:
        _storage_repository: StorageRepository = StorageRepository()
        storage_data = await _storage_repository.get_all(
            records_per_page=10000,
            warehouse_id=warehouse_id,
        )

        return [
            StorageItem(
                id=i.product_id or i.material_id,
                name=i.product.name if i.product else i.material.name,
                quantity=i.quantity,
                material_id=i.material_id,
                product_id=i.product_id,
                stored_type=i.stored_type,
            )
            for i in storage_data.data
        ]

    def generate_map(self, content: list[StorageItem]) -> dict[UUID, StorageItem]:
        storage_map = {}

        for storage_row in content:
            row_id = to_uuid(storage_row.id)
            storage_map[row_id] = storage_row

        return storage_map
