from db.db_connector import DBConnector
from db.models import Task
from models import TaskFilters

from use_cases.tasks._shared import build_task_conditions


async def list_tasks(connector: DBConnector, filters: TaskFilters) -> list[Task]:
    conditions: list = build_task_conditions(filters)
    tasks: list[Task] = await connector.get_many(Task, *conditions, order_by=[Task.task_id])

    return tasks
