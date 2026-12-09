from fastapi import HTTPException, status
from db.db_connector import DBConnector
from db.models import User
from models import UserFilters
from sqlalchemy import ColumnElement


ENTITY_NAME: str = "User"


async def get_user_or_raise(connector: DBConnector, user_id: int) -> User:
    user: User | None = await connector.get_by_id(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{ENTITY_NAME} with id '{user_id}' does not exist",
        )

    return user


def build_user_conditions(filters: UserFilters) -> list[ColumnElement[bool]]:
    conditions: list[ColumnElement[bool]] = []

    if filters.is_admin is not None:
        conditions.append(User.is_admin == filters.is_admin)
    if filters.username_contains:
        conditions.append(User.username.ilike(f"%{filters.username_contains}%"))

    # Task.priority >= filters.min_priority
    # Task.priority <= filters.max_priority

    return conditions
