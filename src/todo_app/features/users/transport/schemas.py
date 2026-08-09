from datetime import datetime

from pydantic import BaseModel


class UserCreateRequest(BaseModel):
    name: str
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool
    created_at: datetime


class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: str | None = None
    is_active: bool | None = None


class UsersResponse(BaseModel):
    users_data: list[UserResponse]
