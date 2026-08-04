from dataclasses import dataclass

from datetime import datetime


@dataclass(frozen=True)
class User:
    id: int
    name: str
    email: str
    hashed_password: str
    is_active: bool
    created_at: datetime


@dataclass(frozen=True)
class UpdateUser:

    name: str | None = None
    email: str | None = None
    is_active: bool | None = None


@dataclass(frozen=True)
class NewUser:
    name: str
    email: str
    hashed_password: str
    is_active: bool = True


@dataclass(frozen=True)
class UserRegistration:
    name: str
    email: str
    raw_password: str
