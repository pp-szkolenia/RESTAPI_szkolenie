from models import TaskCreate, TaskReplace, TaskPatch
from use_cases.tasks import (create_task, create_tasks_bulk,
                             get_task, list_tasks, patch_task, replace_task, delete_task)


class TasksController:
    async def list_tasks(self) -> dict:
        tasks: list[dict] = await list_tasks()
        return {"count": len(tasks), "result": tasks}

    async def get_task(self, task_id: int) -> dict:
        task: dict = await get_task(task_id)
        return {"result": task}

    async def create_task(self, payload: TaskCreate) -> dict:
        task: dict = await create_task(payload)
        return {"message": "New task added", "details": task}

    async def create_tasks_bulk(self, payloads: list[TaskCreate]) -> dict:
        tasks: list[dict] = await create_tasks_bulk(payloads)
        return {
            "message": f"{len(tasks)} new tasks added",
            "count": len(tasks),
            "details": tasks,
        }

    async def replace_task(self, task_id: int, payload: TaskReplace) -> dict:
        task: dict = await replace_task(task_id, payload)
        return {"message": f"Task with id {task_id} updated", "new_value": task}

    async def patch_task(self, task_id: int, payload: TaskPatch) -> dict:
        task, updated_fields = await patch_task(task_id, payload)
        return {
            "message": f"Task with id {task_id} partially updated",
            "updated_fields": updated_fields,
            "new_value": task
        }

    async def delete_task(self, task_id: int) -> None:
        await delete_task(task_id)
