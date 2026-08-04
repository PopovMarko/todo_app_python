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


class UsersResponse(BaseModel):
    users_data: list[UserResponse]
