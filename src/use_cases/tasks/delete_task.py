import logging

from core.security import ensure_owner_or_admin
from db.db_connector import DBConnector
from db.models import Task
from models import TokenData
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def delete_task(connector: DBConnector, task_id: int, actor: TokenData) -> None:
    task: Task = await get_task_or_raise(connector, task_id)
    ensure_owner_or_admin(actor, task.owner_id)
    await connector.delete(task)
    logger.debug(f"Task deleted: {task_id}")
