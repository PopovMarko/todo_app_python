from todo_app.core.entities.user import NewUser, UserRegistration, User
from todo_app.features.users.service.interfaces import UserRepositoryInterface
from todo_app.features.users.service.exceptions import (
    EmailAlreadyInUseError,
    UserNotFoundError,
)
from bcrypt import hashpw, gensalt


def hash_password(raw_password: str) -> str:
    salt = gensalt()
    byte_password = raw_password.encode("utf-8")
    return hashpw(byte_password, salt).decode("utf-8")


class UserService:
    def __init__(self, repository: UserRepositoryInterface):
        self.repository = repository

    def register_user(self, user_dto: UserRegistration) -> User:
        try:
            self.repository.get_user_by_email(user_dto.email)
            raise EmailAlreadyInUseError(user_dto.email)
        except UserNotFoundError:
            pass

        hashed_password = hash_password(user_dto.raw_password)
        new_user = NewUser(user_dto.name, user_dto.email, hashed_password, True)
        return self.repository.create_user(new_user)

    def get_user_by_id(self, user_id: int) -> User:
        return self.repository.get_user_by_id(user_id)

    def get_users(self, limit: int = 100, offset: int = 0) -> list[User]:
        return self.repository.get_users(limit, offset)
