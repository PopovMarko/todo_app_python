from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class User:

    user_id: int
    name: str
    email: str
    hashed_password: str
    is_active: bool
    created_at: datetime


@dataclass(frozen=True)
class NewUser:

    name: str | None = None
    email: str | None = None
    hashed_password: str | None = None
    is_active: bool | None = None
