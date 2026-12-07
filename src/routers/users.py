from fastapi import APIRouter, Depends, status

from controllers.users_controller import UsersController
from models import UserCreate

router = APIRouter(prefix="/users", tags=["users"])


def get_controller() -> UsersController:
    return UsersController()


@router.get("", description="Get all users")
async def get_users(controller: UsersController = Depends(get_controller)) -> dict:
    return await controller.list_users()


@router.get("/{user_id}", description="Get a single user")
async def get_user(
    user_id: int,
    controller: UsersController = Depends(get_controller),
) -> dict:
    return await controller.get_user(user_id)


@router.post("", status_code=status.HTTP_201_CREATED, description="Add a new user")
async def create_user(
    payload: UserCreate,
    controller: UsersController = Depends(get_controller),
) -> dict:
    return await controller.create_user(payload)


@router.post(
    "/bulk",
    status_code=status.HTTP_201_CREATED,
    description="Add many users in a single request",
)
async def create_users_bulk(
    payload: list[UserCreate],
    controller: UsersController = Depends(get_controller),
) -> dict:
    return await controller.create_users_bulk(payload)
