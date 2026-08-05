from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class SaleItem:
    product_id: int
    quantity: int
    unit_price: Decimal
    line_total: Decimal


@dataclass
class Sale:
    id: int | None
    invoice_number: str
    customer_id: int | None
    subtotal: Decimal
    discount: Decimal
    grand_total: Decimal
    amount_paid: Decimal
    payment_method: str
    status: str
    created_by: int
    created_at: datetime | None = None