import logging

from db.db_connector import DBConnector
from db.models import Task
from models import TaskCreate

logger: logging.Logger = logging.getLogger(__name__)


async def create_task(connector: DBConnector, payload: TaskCreate) -> Task:
    task: Task = await connector.insert(Task(**payload.model_dump()))
    logger.debug(f"Task created: {task.task_id}")
    return task
