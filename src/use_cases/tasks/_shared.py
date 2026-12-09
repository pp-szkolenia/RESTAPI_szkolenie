from fastapi import HTTPException, status
from models import TaskFilters
from sqlalchemy import ColumnElement
from db.db_connector import DBConnector
from db.models import Task

ENTITY_NAME: str = "Task"


async def get_task_or_raise(connector: DBConnector, task_id: int) -> Task:
    task: Task | None = await connector.get_by_id(Task, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{ENTITY_NAME} with id '{task_id}' does not exist",
        )
    return task


def build_task_conditions(filters: TaskFilters) -> list[ColumnElement[bool]]:
    conditions: list[ColumnElement[bool]] = []

    if filters.is_completed is not None:
        conditions.append(Task.is_completed == filters.is_completed)
    if filters.owner_id is not None:
        conditions.append(Task.owner_id == filters.owner_id)
    if filters.min_priority is not None:
        conditions.append(Task.priority >= filters.min_priority)
    if filters.max_priority is not None:
        conditions.append(Task.priority <= filters.max_priority)
    if filters.title_contains:
        conditions.append(Task.title.ilike(f"%{filters.title_contains}%"))

    return conditions
