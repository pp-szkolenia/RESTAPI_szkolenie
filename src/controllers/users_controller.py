from models import (UserCreate, UserPatch, UserReplace, GetSingleUserResponse, GetAllUsersResponse,
                    PostUsersBulkResponse, PostUserResponse, PutUserResponse, PatchUserResponse,
                    UserResponse)
from use_cases.users import (create_user, create_users_bulk, get_user,
                             list_users, replace_user, patch_user, delete_user)


PUBLIC_FIELDS = ("user_id", "username", "email", "is_admin", "created_at")


def _public(user: dict) -> dict:
    return {field: user[field] for field in PUBLIC_FIELDS}


class UsersController:
    async def list_users(self) -> GetAllUsersResponse:
        users: list[dict] = await list_users()
        users: list[UserResponse] = [UserResponse.model_validate(user) for user in users]

        return GetAllUsersResponse(count=len(users), result=users)

    async def get_user(self, user_id: int) -> GetSingleUserResponse:
        user: dict = await get_user(user_id)
        user: UserResponse = UserResponse.model_validate(user)
        return GetSingleUserResponse(result=user)

    async def create_user(self, payload: UserCreate) -> PostUserResponse:
        user: dict = await create_user(payload)
        user: UserResponse = UserResponse.model_validate(user)
        return PostUserResponse(message="New user added", details=user)

    async def create_users_bulk(self, payloads: list[UserCreate]) -> PostUsersBulkResponse:
        users: list[dict] = await create_users_bulk(payloads)
        users: list[UserResponse] = [UserResponse.model_validate(user) for user in users]
        return PostUsersBulkResponse(message=f"{len(users)} new users added",
                                     count=len(users), details=users)

    async def replace_user(self, user_id: int, payload: UserReplace) -> PutUserResponse:
        user: dict = await replace_user(user_id, payload)
        user: UserResponse = UserResponse.model_validate(user)
        return PutUserResponse(message=f"User with id {user_id} updated", new_value=user)

    async def patch_user(self, user_id: int, payload: UserPatch) -> PatchUserResponse:
        user, updated_fields = await patch_user(user_id, payload)
        user: UserResponse = UserResponse.model_validate(user)
        return PatchUserResponse(message=f"User with id {user_id} partially updated",
                                 updated_fields=updated_fields, new_value=user)

    async def delete_user(self, user_id: int) -> None:
        await delete_user(user_id)
