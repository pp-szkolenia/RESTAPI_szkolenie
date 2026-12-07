from fastapi import APIRouter, Depends, status

from controllers.users_controller import UsersController
from models import UserCreate, UserPatch, UserReplace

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


@router.put("/{user_id}", description="Replace a whole user")
async def replace_user(
    user_id: int,
    payload: UserReplace,
    controller: UsersController = Depends(get_controller),
) -> dict:
    return await controller.replace_user(user_id, payload)


@router.patch("/{user_id}", description="Update selected fields of a user")
async def patch_user(
    user_id: int,
    payload: UserPatch,
    controller: UsersController = Depends(get_controller),
) -> dict:
    return await controller.patch_user(user_id, payload)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    description="Delete a user together with their tasks",
)
async def delete_user(
    user_id: int,
    controller: UsersController = Depends(get_controller),
) -> None:
    await controller.delete_user(user_id)
