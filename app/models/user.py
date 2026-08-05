from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    id: int | None
    full_name: str
    username: str
    password_hash: str
    role: str = "cashier"
    is_active: bool = True
    created_at: datetime | None = None
    updated_at: datetime | None = None