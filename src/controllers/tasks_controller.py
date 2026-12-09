from models import (TaskCreate, TaskReplace, TaskPatch, TaskResponse, GetSingleTaskResponse,
                    GetAllTasksResponse, PostTasksBulkResponse, PostTaskResponse, PutTaskResponse,
                    PatchTaskResponse, TaskFilters)
from use_cases.tasks import (create_task, create_tasks_bulk,
                             get_task, list_tasks, patch_task, replace_task, delete_task)
from db.db_connector import DBConnector
from db.models import Task


class TasksController:
    def __init__(self, connector: DBConnector) -> None:
        self._connector: DBConnector = connector

    async def list_tasks(self, filters: TaskFilters) -> GetAllTasksResponse:
        tasks: list[Task] = await list_tasks(self._connector, filters)
        tasks: list[TaskResponse] = [TaskResponse.model_validate(task) for task in tasks]
        return GetAllTasksResponse(count=len(tasks), result=tasks)

    async def get_task(self, task_id: int) -> GetSingleTaskResponse:
        task: Task = await get_task(self._connector, task_id)
        task: TaskResponse = TaskResponse.model_validate(task)
        return GetSingleTaskResponse(result=task)

    async def create_task(self, payload: TaskCreate) -> PostTaskResponse:
        task: Task = await create_task(self._connector, payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PostTaskResponse(message="New task added", details=task)

    async def create_tasks_bulk(self, payloads: list[TaskCreate]) -> PostTasksBulkResponse:
        tasks: list[Task] = await create_tasks_bulk(self._connector, payloads)
        tasks: list[TaskResponse] = [TaskResponse.model_validate(task) for task in tasks]
        return PostTasksBulkResponse(message=f"{len(tasks)} new tasks added",
                                     count=len(tasks), details=tasks)

    async def replace_task(self, task_id: int, payload: TaskReplace) -> PutTaskResponse:
        task: Task = await replace_task(self._connector, task_id, payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PutTaskResponse(message=f"Task with id {task_id} updated",
                               new_value=task)

    async def patch_task(self, task_id: int, payload: TaskPatch) -> PatchTaskResponse:
        task, updated_fields = await patch_task(self._connector, task_id, payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PatchTaskResponse(
            message=f"Task with id {task_id} partially updated",
            updated_fields=updated_fields, new_value=task)

    async def delete_task(self, task_id: int) -> None:
        await delete_task(self._connector, task_id)
