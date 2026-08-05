from decimal import Decimal, InvalidOperation

from app.models.stock_transaction import StockTransaction
from app.repositories.stock_repository import StockRepository


class StockService:
    VALID_TYPES = {
        "stock_in",
        "stock_out",
        "adjustment",
    }

    @staticmethod
    def get_all_transactions() -> list[dict]:
        return StockRepository.get_all_transactions()

    @staticmethod
    def get_active_products() -> list[dict]:
        return StockRepository.get_active_products()

    @staticmethod
    def get_active_suppliers() -> list[dict]:
        return StockRepository.get_active_suppliers()

    @staticmethod
    def create_transaction(
        product_id: int,
        supplier_id: int | None,
        transaction_type: str,
        quantity: str,
        unit_cost: str,
        reference_note: str,
        created_by: int,
    ) -> int:
        if product_id <= 0:
            raise ValueError("Please select a valid product.")

        if supplier_id is not None and supplier_id <= 0:
            raise ValueError("Please select a valid supplier.")

        clean_type = transaction_type.strip().lower()

        if clean_type not in StockService.VALID_TYPES:
            raise ValueError("Please select a valid transaction type.")

        try:
            clean_quantity = int(quantity.strip())
        except ValueError as error:
            raise ValueError(
                "Quantity must be a whole number."
            ) from error

        if clean_quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        if clean_type in {"stock_in", "stock_out"}:
            if clean_quantity == 0:
                raise ValueError(
                    "Quantity must be greater than zero."
                )

        clean_unit_cost: Decimal | None = None

        if unit_cost.strip():
            try:
                clean_unit_cost = Decimal(
                    unit_cost.strip()
                )
            except InvalidOperation as error:
                raise ValueError(
                    "Unit cost must be a valid number."
                ) from error

            if clean_unit_cost < 0:
                raise ValueError(
                    "Unit cost cannot be negative."
                )

        if clean_type == "stock_in" and clean_unit_cost is None:
            raise ValueError(
                "Unit cost is required for stock-in."
            )

        if clean_type == "stock_out":
            supplier_id = None
            clean_unit_cost = None

        clean_reference_note = (
            reference_note.strip() or None
        )

        if clean_reference_note and len(clean_reference_note) > 255:
            raise ValueError(
                "Reference note cannot exceed 255 characters."
            )

        if created_by <= 0:
            raise ValueError("A valid user is required.")

        transaction = StockTransaction(
            id=None,
            product_id=product_id,
            supplier_id=supplier_id,
            transaction_type=clean_type,
            quantity=clean_quantity,
            unit_cost=clean_unit_cost,
            reference_note=clean_reference_note,
            created_by=created_by,
        )

        return StockRepository.create_transaction(
            transaction
        )