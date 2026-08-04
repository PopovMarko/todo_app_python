from todo_app.core.exceptions import NotFoundError, ConflictError


class UserNotFoundError(NotFoundError):
    def __init__(self, user_id: int | None = None, email: str | None = None):
        self.user_id = user_id
        self.email = email
        super().__init__(f"User not found: Id={self.user_id}, Email={self.email}")


class EmailAlreadyInUseError(ConflictError):
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Email {self.email} already in use")
