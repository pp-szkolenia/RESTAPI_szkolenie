from models import (UserCreate, UserPatch, UserReplace, GetSingleUserResponse, GetAllUsersResponse,
                    PostUsersBulkResponse, PostUserResponse, PutUserResponse, PatchUserResponse,
                    UserResponse, UserFilters, TokenData)
from use_cases.users import (create_user, create_users_bulk, get_user,
                             list_users, replace_user, patch_user, delete_user)
from db.db_connector import DBConnector
from db.models import User


class UsersController:
    def __init__(self, connector: DBConnector):
        self._connector: DBConnector = connector

    async def list_users(self, filters: UserFilters, actor: TokenData) -> GetAllUsersResponse:
        users: list[User] = await list_users(self._connector, filters, actor)
        users: list[UserResponse] = [UserResponse.model_validate(user) for user in users]

        return GetAllUsersResponse(count=len(users), result=users)

    async def get_user(self, user_id: int, actor: TokenData) -> GetSingleUserResponse:
        user: User = await get_user(self._connector, user_id, actor)
        user: UserResponse = UserResponse.model_validate(user)
        return GetSingleUserResponse(result=user)

    async def create_user(self, payload: UserCreate) -> PostUserResponse:
        user: User = await create_user(self._connector, payload)
        user: UserResponse = UserResponse.model_validate(user)
        return PostUserResponse(message="New user added", details=user)

    async def create_users_bulk(self, payloads: list[UserCreate],
                                actor: TokenData) -> PostUsersBulkResponse:
        users: list[User] = await create_users_bulk(self._connector, payloads, actor)
        users: list[UserResponse] = [UserResponse.model_validate(user) for user in users]
        return PostUsersBulkResponse(message=f"{len(users)} new users added",
                                     count=len(users), details=users)

    async def replace_user(self, user_id: int, payload: UserReplace,
                           actor: TokenData) -> PutUserResponse:
        user: User = await replace_user(self._connector, user_id, payload, actor)
        user: UserResponse = UserResponse.model_validate(user)
        return PutUserResponse(message=f"User with id {user_id} updated", new_value=user)

    async def patch_user(self, user_id: int, payload: UserPatch,
                         actor: TokenData) -> PatchUserResponse:
        user, updated_fields = await patch_user(self._connector, user_id, payload, actor)
        user: UserResponse = UserResponse.model_validate(user)
        return PatchUserResponse(message=f"User with id {user_id} partially updated",
                                 updated_fields=updated_fields, new_value=user)

    async def delete_user(self, user_id: int, actor: TokenData) -> None:
        await delete_user(self._connector, user_id, actor)
