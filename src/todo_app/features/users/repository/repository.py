from todo_app.core.entities.user import User, NewUser, UpdateUser
from todo_app.features.users.service.exceptions import UserNotFoundError
from todo_app.features.users.service.interfaces import UserRepositoryInterface
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from todo_app.features.users.repository.models import UserModel


class SqlUserRepository(UserRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self.session = session

    def _to_entity(self, user_model: UserModel) -> User:
        return User(
            id=user_model.id,
            name=user_model.name,
            email=user_model.email,
            hashed_password=user_model.hashed_password,
            is_active=user_model.is_active,
            created_at=user_model.created_at,
        )

    async def get_user_by_id(self, user_id: int) -> User:
        stmt = select(UserModel).where(UserModel.id == user_id)
        user = await self.session.scalar(stmt)
        if user is None:
            raise UserNotFoundError(user_id)
        return self._to_entity(user)

    async def create_user(self, new_user: NewUser) -> User:
        model = UserModel(
            name=new_user.name,
            email=new_user.email,
            hashed_password=new_user.hashed_password,
            is_active=new_user.is_active,
        )
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)

        return self._to_entity(model)

    async def get_user_by_email(self, email: str) -> User:
        stmt = select(UserModel).where(UserModel.email == email)
        user = await self.session.scalar(stmt)
        if user is None:
            raise UserNotFoundError(None, email)
        return self._to_entity(user)

    async def get_users(self, limit: int = 100, offset: int = 0) -> list[User]:
        stmt = select(UserModel).limit(limit).offset(offset)
        users = await self.session.scalars(stmt)
        return [self._to_entity(user) for user in users]

    async def update_user(self, user_id: int, user_patch: UpdateUser) -> User:
        stmt = select(UserModel).where(UserModel.id == user_id)
        model = await self.session.scalar(stmt)

        if model is None:
            raise UserNotFoundError(user_id)

        if user_patch.name is not None:
            model.name = user_patch.name
        else:
            model.name = model.name

        if user_patch.email is not None:
            model.email = user_patch.email
        else:
            model.email = model.email

        if user_patch.is_active is not None:
            model.is_active = user_patch.is_active
        else:
            model.is_active = model.is_active

        await self.session.flush()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def delete_user(self, user_id: int) -> None:
        stmt = delete(UserModel).where(UserModel.id == user_id)
        await self.session.execute(stmt)
        await self.session.flush()
