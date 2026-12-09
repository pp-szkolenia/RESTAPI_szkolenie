import logging

from db.db_connector import DBConnector
from db.models import Task
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def delete_task(connector: DBConnector, task_id: int) -> None:
    task: Task = await get_task_or_raise(connector, task_id)
    await connector.delete(task)
    logger.debug(f"Task deleted: {task_id}")
