from datetime import datetime

from data import users
from models import UserCreate
from use_cases.users._shared import next_user_id, ensure_unique


async def create_user(payload: UserCreate) -> dict:
    await ensure_unique(payload.username, payload.email)

    user: dict = {
        "user_id": next_user_id(),
        **payload.model_dump(),
        "created_at": datetime.now(),
    }
    users.append(user)

    return user
