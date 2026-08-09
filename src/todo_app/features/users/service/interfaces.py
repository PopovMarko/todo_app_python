from abc import ABC, abstractmethod
from todo_app.core.entities.user import UpdateUser, User, NewUser


class UserRepositoryInterface(ABC):

    @abstractmethod
    async def create_user(self, new_user: NewUser) -> User: ...

    @abstractmethod
    async def get_user_by_id(self, user_id: int) -> User: ...

    @abstractmethod
    async def get_user_by_email(self, email: str) -> User: ...

    @abstractmethod
    async def get_users(self, limit: int = 100, offset: int = 0) -> list[User]: ...

    @abstractmethod
    async def update_user(self, user_id: int, user_patch: UpdateUser) -> User: ...

    @abstractmethod
    async def delete_user(self, user_id: int) -> None: ...
