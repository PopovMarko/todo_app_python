from abc import ABC, abstractmethod
from todo_app.core.entities.user import User, NewUser


class UserRepositoryInterface(ABC):

    @abstractmethod
    def create_user(self, new_user: NewUser) -> User: ...

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> User: ...

    @abstractmethod
    def get_user_by_email(self, email: str) -> User: ...

    @abstractmethod
    def get_users(self, limit: int = 100, offset: int = 0) -> list[User]: ...

    @abstractmethod
    def update_user(self, user_patch: User) -> User: ...

    @abstractmethod
    def delete_user(self, user_id: int) -> None: ...
