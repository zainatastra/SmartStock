from dataclasses import dataclass
from datetime import datetime


@dataclass
class Customer:
    id: int | None
    name: str
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    is_active: bool = True
    created_at: datetime | None = None
    updated_at: datetime | None = None