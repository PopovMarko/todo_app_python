from todo_app.core.entities.user import NewUser, UpdateUser, UserRegistration, User
from todo_app.features.users.service.interfaces import UserRepositoryInterface
from todo_app.features.users.service.exceptions import (
    EmailAlreadyInUseError,
    UserNotFoundError,
)
from bcrypt import hashpw, gensalt
import asyncio


def hash_password(raw_password: str) -> str:
    salt = gensalt()
    byte_password = raw_password.encode("utf-8")
    return hashpw(byte_password, salt).decode("utf-8")


class UserService:
    def __init__(self, repository: UserRepositoryInterface):
        self.repository = repository

    async def register_user(self, user_dto: UserRegistration) -> User:
        try:
            await self.repository.get_user_by_email(user_dto.email)
            raise EmailAlreadyInUseError(user_dto.email)
        except UserNotFoundError:
            pass

        hashed_password = await asyncio.to_thread(hash_password, user_dto.raw_password)
        new_user = NewUser(user_dto.name, user_dto.email, hashed_password, True)
        return await self.repository.create_user(new_user)

    async def get_user_by_id(self, user_id: int) -> User:
        return await self.repository.get_user_by_id(user_id)

    async def get_users(self, limit: int = 100, offset: int = 0) -> list[User]:
        return await self.repository.get_users(limit, offset)

    async def update_user(self, user_id: int, user_patch: UpdateUser) -> User:
        if user_patch.email is not None:
            try:
                user = await self.repository.get_user_by_email(user_patch.email)
                if user.id != user_id:
                    raise EmailAlreadyInUseError(user_patch.email)
            except UserNotFoundError:
                pass
        return await self.repository.update_user(user_id, user_patch)

    async def delete_user(self, user_id: int):
        await self.repository.delete_user(user_id)
