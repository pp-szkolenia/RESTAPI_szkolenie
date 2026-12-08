from datetime import datetime

from data import users
from models import UserCreate
from use_cases.users._shared import next_user_id, ensure_unique
from core.exceptions import DuplicateRecordError
from use_cases.users.create_user import create_user


async def create_users_bulk(payloads: list[UserCreate]) -> list[dict]:
    for index, payload in enumerate(payloads):
        previous: list[UserCreate] = payloads[:index]

        if any(other.username == payload.username for other in previous):
            raise DuplicateRecordError("User", "username", payload.username)
        if any(other.email == payload.email for other in previous):
            raise DuplicateRecordError("User", "email", payload.email)

        await ensure_unique(payload.username, payload.email)

    return [await create_user(payload) for payload in payloads]
