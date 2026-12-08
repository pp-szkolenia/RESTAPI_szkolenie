from models import (TaskCreate, TaskReplace, TaskPatch, TaskResponse, GetSingleTaskResponse,
                    GetAllTasksResponse, PostTasksBulkResponse, PostTaskResponse, PutTaskResponse,
                    PatchTaskResponse)
from use_cases.tasks import (create_task, create_tasks_bulk,
                             get_task, list_tasks, patch_task, replace_task, delete_task)


class TasksController:
    async def list_tasks(self) -> GetAllTasksResponse:
        tasks: list[dict] = await list_tasks()
        tasks: list[TaskResponse] = [TaskResponse.model_validate(task) for task in tasks]
        return GetAllTasksResponse(count=len(tasks), result=tasks)

    async def get_task(self, task_id: int) -> GetSingleTaskResponse:
        task: dict = await get_task(task_id)
        task: TaskResponse = TaskResponse.model_validate(task)
        return GetSingleTaskResponse(result=task)

    async def create_task(self, payload: TaskCreate) -> PostTaskResponse:
        task: dict = await create_task(payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PostTaskResponse(message="New task added", details=task)

    async def create_tasks_bulk(self, payloads: list[TaskCreate]) -> PostTasksBulkResponse:
        tasks: list[dict] = await create_tasks_bulk(payloads)
        tasks: list[TaskResponse] = [TaskResponse.model_validate(task) for task in tasks]
        return PostTasksBulkResponse(message=f"{len(tasks)} new tasks added",
                                     count=len(tasks), details=tasks)

    async def replace_task(self, task_id: int, payload: TaskReplace) -> PutTaskResponse:
        task: dict = await replace_task(task_id, payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PutTaskResponse(message=f"Task with id {task_id} updated",
                               new_value=task)

    async def patch_task(self, task_id: int, payload: TaskPatch) -> PatchTaskResponse:
        task, updated_fields = await patch_task(task_id, payload)
        task: TaskResponse = TaskResponse.model_validate(task)
        return PatchTaskResponse(
            message=f"Task with id {task_id} partially updated",
            updated_fields=updated_fields, new_value=task)

    async def delete_task(self, task_id: int) -> None:
        await delete_task(task_id)
