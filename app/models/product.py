from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Product:
    id: int | None
    category_id: int
    supplier_id: int | None
    name: str
    sku: str
    description: str | None
    purchase_price: Decimal
    sale_price: Decimal
    quantity: int
    reorder_level: int
    is_active: bool = True
    created_at: datetime | None = None
    updated_at: datetime | None = None