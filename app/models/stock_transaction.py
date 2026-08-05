from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class StockTransaction:
    id: int | None
    product_id: int
    supplier_id: int | None
    transaction_type: str
    quantity: int
    unit_cost: Decimal | None
    reference_note: str | None
    created_by: int
    created_at: datetime | None = None