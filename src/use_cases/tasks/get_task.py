from db.db_connector import DBConnector
from db.models import Task
from use_cases.tasks._shared import get_task_or_raise


async def get_task(connector: DBConnector, task_id: int) -> Task:
    return await get_task_or_raise(connector, task_id)
