from db.db_connector import DBConnector
from db.models import Task


async def list_tasks(connector: DBConnector) -> list[Task]:
    tasks: list[Task] = await connector.get_many(Task, order_by=[Task.task_id])

    return tasks
