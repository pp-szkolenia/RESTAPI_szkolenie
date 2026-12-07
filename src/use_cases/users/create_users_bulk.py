from datetime import datetime

from data import users
from models import UserCreate
from use_cases.users._shared import next_user_id


async def create_users_bulk(payloads: list[UserCreate]) -> list[dict]:
    new_users: list[dict] = []
    next_id: int = next_user_id()

    for index, payload in enumerate(payloads):
        new_users.append(
            {
                "user_id": next_id + index,
                **payload.model_dump(),
                "created_at": datetime.now(),
            }
        )

    users.extend(new_users)

    return new_users
