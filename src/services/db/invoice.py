from src.infrastructure.models import Invoice, InvoiceSnapshot, InvoiceType
from src.repository import InvoiceRepository
from src.repository.exc import FetchError, UpdateError
from src.repository.impl import (
    InvoiceItemsRepository,
    InvoiceSnapshotRepository,
    StorageRepository,
)
from src.services.exc import ProcessingError

from ._base_service import BaseService
from .invoice_mapper import InvoiceMapperService


class InvoiceService(BaseService):
    _repository = InvoiceRepository()
    _mapper = InvoiceMapperService()

    async def approve(self, id: int, **kwargs):
        # fetch root invoice
        invoice: Invoice = await self._repository.get_by_condition(id=id)

        match invoice.invoice_type:
            case InvoiceType.INCOMING:
                return await self.__credit_warehouse(invoice)
            case InvoiceType.OUTGOING:
                return await self.__write_off_items(invoice)
            case InvoiceType.TRANSFER:
                return await self.__transfer_items(invoice)
            case _:
                return None

    async def __credit_warehouse(self, invoice: Invoice):
        _snapshot_repository = InvoiceSnapshotRepository()
        _items_repository = InvoiceItemsRepository()

        invoice.items = [
            invoice_item.to_dict()
            for invoice_item in (
                await _items_repository.get_all(
                    records_per_page=10000, invoice_id=invoice.id
                )
            ).data
        ]

        try:
            snapshot = await _snapshot_repository.get_by_condition(
                invoice_id=invoice.id
            )
        except FetchError:
            snapshot = None

        diff_storage_map = self._mapper.calculate_difference(invoice, snapshot)

        if len(diff_storage_map) == 0:
            return False

        storage_map = await self._mapper.generate_storage_from_diff(
            invoice, diff_storage_map, invoice.recipient_warehouse_id
        )

        try:
            _storage_repository = StorageRepository()
            await _storage_repository.bulk_quantity_update(
                invoice.recipient_warehouse_id,
                filter(lambda x: x.updated, list(storage_map.values())),
            )
        except UpdateError:
            raise ProcessingError("Ошибка проведения накладной!")

        await self._repository.update(invoice.id, {"is_approved": True})
        await self.__save_snapshot(invoice, snapshot)

        return True

    async def __write_off_items(self, invoice: Invoice):
        _snapshot_repository = InvoiceSnapshotRepository()
        _items_repository = InvoiceItemsRepository()

        invoice.items = [
            invoice_item.to_dict()
            for invoice_item in (
                await _items_repository.get_all(
                    records_per_page=10000, invoice_id=invoice.id
                )
            ).data
        ]

        try:
            snapshot = await _snapshot_repository.get_by_condition(
                invoice_id=invoice.id
            )
        except FetchError:
            snapshot = None

        diff_map = self._mapper.calculate_difference(invoice, snapshot)

        if len(diff_map) == 0:
            return False

        diff_map = self._mapper.revert_map(diff_map)

        sender_map = await self._mapper.generate_storage_from_diff(
            invoice, diff_map, invoice.sender_warehouse_id
        )

        try:
            _storage_repository = StorageRepository()
            await _storage_repository.bulk_quantity_update(
                invoice.sender_warehouse_id,
                filter(lambda x: x.updated, list(sender_map.values())),
            )
        except UpdateError:
            raise ProcessingError("Ошибка проведения накладной!")

        await self._repository.update(invoice.id, {"is_approved": True})
        await self.__save_snapshot(invoice, snapshot)

        return True

    async def __transfer_items(self, invoice: Invoice):
        _snapshot_repository = InvoiceSnapshotRepository()
        _items_repository = InvoiceItemsRepository()

        # start to item transfer
        invoice.items = [
            invoice_item.to_dict()
            for invoice_item in (
                await _items_repository.get_all(
                    records_per_page=10000, invoice_id=invoice.id
                )
            ).data
        ]

        try:
            snapshot = await _snapshot_repository.get_by_condition(
                invoice_id=invoice.id
            )
        except FetchError:
            snapshot = None

        recipient_diff_map = self._mapper.calculate_difference(invoice, snapshot)
        sender_diff_map = self._mapper.revert_map(recipient_diff_map)

        recipient_map = await self._mapper.generate_storage_from_diff(
            invoice, recipient_diff_map, invoice.recipient_warehouse_id
        )
        sender_map = await self._mapper.generate_storage_from_diff(
            invoice, sender_diff_map, invoice.sender_warehouse_id
        )

        try:
            _storage_repository = StorageRepository()
            await _storage_repository.bulk_quantity_update(
                invoice.recipient_warehouse_id,
                filter(lambda x: x.updated, list(recipient_map.values())),
            )
            await _storage_repository.bulk_quantity_update(
                invoice.sender_warehouse_id,
                filter(lambda x: x.updated, list(sender_map.values())),
            )
        except UpdateError:
            raise ProcessingError("Ошибка проведения накладной!")

        await self._repository.update(invoice.id, {"is_approved": True})
        await self.__save_snapshot(invoice, snapshot)

        return True

    async def __save_snapshot(
        self, invoice: Invoice, snapshot: InvoiceSnapshot | None = None
    ):
        _snapshot_repository = InvoiceSnapshotRepository()

        if not snapshot:
            return await _snapshot_repository.create(
                {
                    "items": list(
                        map(
                            lambda x: {
                                "id": x.get("material_id") or x.get("product_id"),
                                "name": x.get("name"),
                                "quantity": x.get("quantity"),
                                "stored_type": x.get("stored_type").value,
                                "material_id": x.get("material_id"),
                                "product_id": x.get("product_id"),
                            },
                            invoice.items,
                        )
                    ),
                    "invoice_id": invoice.id,
                    "recipient_warehouse_id": invoice.recipient_warehouse_id,
                    "sender_warehouse_id": invoice.sender_warehouse_id,
                }
            )

        return await _snapshot_repository.update(
            snapshot.id,
            {
                "items": list(
                    map(
                        lambda x: {
                            "id": x.get("material_id") or x.get("product_id"),
                            "name": x.get("name"),
                            "quantity": x.get("quantity"),
                            "stored_type": x.get("stored_type").value,
                            "material_id": x.get("material_id"),
                            "product_id": x.get("product_id"),
                        },
                        invoice.items,
                    )
                ),
                "invoice_id": invoice.id,
                "recipient_warehouse_id": invoice.recipient_warehouse_id,
                "sender_warehouse_id": invoice.sender_warehouse_id,
            },
        )
