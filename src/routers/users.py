from fastapi import APIRouter, Depends, status, Query
from typing import Annotated
from pydantic import Field
from controllers.users_controller import UsersController
from models import (UserCreate, UserPatch, UserReplace, UserResponse, GetSingleUserResponse,
                    GetAllUsersResponse, PostUsersBulkResponse, PostUserResponse, PutUserResponse,
                    PatchUserResponse, UserFilters, TokenData)
from core.config import config
from core.security import get_current_user
from db.db_connector import DBConnector, get_db_connector


MAX_BULK_SIZE = config["app"]["max_bulk_size"]

router = APIRouter(prefix="/users", tags=["users"])


def get_controller(connector: DBConnector = Depends(get_db_connector)) -> UsersController:
    return UsersController(connector)


@router.get("", description="Get all users", response_model=GetAllUsersResponse)
async def get_users(filters: Annotated[UserFilters, Query()],
                    controller: UsersController = Depends(get_controller),
                    actor: TokenData = Depends(get_current_user)) -> GetAllUsersResponse:
    return await controller.list_users(filters, actor)


@router.get("/{user_id}", description="Get a single user", response_model=GetSingleUserResponse)
async def get_user(
    user_id: int,
    controller: UsersController = Depends(get_controller),
    actor: TokenData = Depends(get_current_user),
) -> GetSingleUserResponse:
    return await controller.get_user(user_id, actor)


@router.post("", status_code=status.HTTP_201_CREATED, description="Add a new user",
             response_model=PostUserResponse)
async def create_user(
    payload: UserCreate,
    controller: UsersController = Depends(get_controller),
) -> PostUserResponse:
    return await controller.create_user(payload)


@router.post(
    "/bulk",
    status_code=status.HTTP_201_CREATED,
    description="Add many users in a single request",
    response_model=PostUsersBulkResponse
)
async def create_users_bulk(
    payload: Annotated[list[UserCreate], Field(max_length=MAX_BULK_SIZE)],
    controller: UsersController = Depends(get_controller),
    actor: TokenData = Depends(get_current_user),
) -> PostUsersBulkResponse:
    return await controller.create_users_bulk(payload, actor)


@router.put("/{user_id}", description="Replace a whole user", response_model=PutUserResponse)
async def replace_user(
    user_id: int,
    payload: UserReplace,
    controller: UsersController = Depends(get_controller),
    actor: TokenData = Depends(get_current_user),
) -> PutUserResponse:
    return await controller.replace_user(user_id, payload, actor)


@router.patch("/{user_id}", description="Update selected fields of a user",
              response_model=PatchUserResponse)
async def patch_user(
    user_id: int,
    payload: UserPatch,
    controller: UsersController = Depends(get_controller),
    actor: TokenData = Depends(get_current_user),
) -> PatchUserResponse:
    return await controller.patch_user(user_id, payload, actor)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    description="Delete a user together with their tasks",
)
async def delete_user(
    user_id: int,
    controller: UsersController = Depends(get_controller),
    actor: TokenData = Depends(get_current_user),
) -> None:
    await controller.delete_user(user_id, actor)
