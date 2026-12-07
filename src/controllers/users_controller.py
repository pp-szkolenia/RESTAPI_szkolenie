from models import UserCreate, UserPatch, UserReplace
from use_cases.users import (create_user, create_users_bulk, get_user,
                             list_users, replace_user, patch_user, delete_user)


PUBLIC_FIELDS = ("user_id", "username", "email", "is_admin", "created_at")


def _public(user: dict) -> dict:
    return {field: user[field] for field in PUBLIC_FIELDS}


class UsersController:
    async def list_users(self) -> dict:
        users: list[dict] = await list_users()
        return {"count": len(users), "result": [_public(user) for user in users]}

    async def get_user(self, user_id: int) -> dict:
        user: dict = await get_user(user_id)
        return {"result": _public(user)}

    async def create_user(self, payload: UserCreate) -> dict:
        user: dict = await create_user(payload)
        return {"message": "New user added", "details": _public(user)}

    async def create_users_bulk(self, payloads: list[UserCreate]) -> dict:
        users: list[dict] = await create_users_bulk(payloads)
        return {
            "message": f"{len(users)} new users added",
            "count": len(users),
            "details": [_public(user) for user in users],
        }

    async def replace_user(self, user_id: int, payload: UserReplace) -> dict:
        user: dict = await replace_user(user_id, payload)
        return {"message": f"User with id {user_id} updated", "new_value": _public(user)}

    async def patch_user(self, user_id: int, payload: UserPatch) -> dict:
        user, updated_fields = await patch_user(user_id, payload)
        return {
            "message": f"User with id {user_id} partially updated",
            "updated_fields": updated_fields,
            "new_value": _public(user),
        }

    async def delete_user(self, user_id: int) -> None:
        await delete_user(user_id)
