import logging

from core.security import ensure_owner_or_admin
from db.db_connector import DBConnector
from db.models import Task
from models import TaskCreate, TokenData

logger: logging.Logger = logging.getLogger(__name__)


async def create_task(connector: DBConnector, payload: TaskCreate, actor: TokenData) -> Task:
    if payload.owner_id is not None:
        ensure_owner_or_admin(actor, payload.owner_id)

    task: Task = await connector.insert(Task(**payload.model_dump()))
    logger.debug(f"Task created: {task.task_id}")
    return task
