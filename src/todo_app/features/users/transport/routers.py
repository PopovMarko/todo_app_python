from fastapi import APIRouter, Depends

from todo_app.core.entities.user import User, UserRegistration, UpdateUser
from todo_app.features.users.service.service import UserService
from todo_app.features.users.transport.schemas import (
    UserCreateRequest,
    UserResponse,
    UsersResponse,
)

router = APIRouter(prefix="/users", tags=["users"])


def to_response(user: User) -> UserResponse:
    return UserResponse(
        user_id=user.user_id,
        name=user.name,
        email=user.email,
        is_active=user.is_active,
        created_at=user.created_at,
    )


@router.post("/")
async def create_user(
    request: UserCreateRequest, service: UserService = Depends(get_user_service)
) -> UserResponse:
    registsation = UserRegistration(request.name, request.email, request.password)

    user = service.register_user(registsation)

    return to_response(user)


@router.get("/{user_id}")
async def get_user(
    user_id: int, service: UserService = Depends(get_user_service)
) -> UserResponse:
    user = service.get_user_by_id(user_id)
    return to_response(user)


@router.get("/")
async def get_users(service: UserService = Depends(get_user_service)):
    users = service.get_users(limit=100, offset=0)
    users_data = [to_response(user) for user in users]
    return UsersResponse(users_data=users_data)


@router.patch("/users/{user_id}")
async def update_user(
    update_user: UpdateUser, service: UserService = Depends(get_user_service)
):
    pass


@router.delete("/{user_id}")
async def delete_user(user_id: int, service: UserService = Depends(get_user_service)):
    pass
