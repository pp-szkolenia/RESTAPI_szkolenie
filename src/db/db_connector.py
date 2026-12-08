from collections.abc import Sequence
from typing import Any, TypeVar

from fastapi import Depends
from sqlalchemy import ColumnElement, select
from sqlalchemy.ext.asyncio import AsyncSession

from db.models.base import Base, get_session

ModelType = TypeVar("ModelType", bound=Base)


class DBConnector:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, model: type[ModelType], record_id: int) -> ModelType | None:
        return await self._session.get(model, record_id)

    async def get_many(
        self,
        model: type[ModelType],
        *conditions: ColumnElement[bool],
        order_by: Sequence[ColumnElement[Any]] = (),
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[ModelType]:
        statement = select(model).where(*conditions).order_by(*order_by)
        result = await self._session.scalars(statement.limit(limit).offset(offset))
        return list(result)

    async def insert(self, instance: ModelType) -> ModelType:
        self._session.add(instance)
        await self._session.commit()
        return instance

    async def insert_many(self, instances: list[ModelType]) -> list[ModelType]:
        self._session.add_all(instances)
        await self._session.commit()
        return instances

    async def update(self, instance: ModelType, **updates: Any) -> ModelType:
        for field_name, value in updates.items():
            setattr(instance, field_name, value)
        await self._session.commit()
        return instance

    async def delete(self, instance: ModelType) -> None:
        await self._session.delete(instance)
        await self._session.commit()

    async def ping(self) -> None:
        await self._session.execute(select(1))


async def get_db_connector(session: AsyncSession = Depends(get_session)) -> DBConnector:
    return DBConnector(session)
