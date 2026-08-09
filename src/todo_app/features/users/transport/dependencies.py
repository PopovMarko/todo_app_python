from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from todo_app.core.db.session import get_db_session
from todo_app.features.users.repository.repository import SqlUserRepository

from todo_app.features.users.service.service import UserService


def get_user_service(session: AsyncSession = Depends(get_db_session)) -> UserService:
    repository = SqlUserRepository(session)
    return UserService(repository)
