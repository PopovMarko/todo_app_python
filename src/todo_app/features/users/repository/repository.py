from datetime import datetime

from todo_app.core.entities.user import User
from todo_app.features.users.service.interfaces import UserRepositoryInterface


class SqlUserRepository(UserRepositoryInterface):
    def get_user(self, user_id: int) -> User:

        return User(1, "name", "email", "risetn", True, datetime.now())
