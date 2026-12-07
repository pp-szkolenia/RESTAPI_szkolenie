from fastapi import APIRouter, status, Depends

from models import TaskCreate, TaskPatch, TaskReplace
from controllers.tasks_controller import TasksController


router = APIRouter(tags=["tasks"], prefix="/tasks")


def get_controller() -> TasksController:
    return TasksController()


@router.get("", description="Get all tasks")
async def get_tasks(controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.list_tasks()


@router.get("/{task_id}", description="Get a single task")
async def get_task(task_id: int, controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.get_task(task_id)


@router.post("", description="Add a new task", status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate, controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.create_task(payload)


@router.post("/bulk", status_code=status.HTTP_201_CREATED, description="Add many tasks in a single request")
async def create_tasks_bulk(payload: list[TaskCreate], controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.create_tasks_bulk(payload)


@router.put("/{task_id}", description="Replace a task")
async def replace_task(task_id: int, payload: TaskReplace, controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.replace_task(task_id, payload)


@router.patch("/{task_id}", description="Patch a task")
async def patch_task(task_id: int, payload: TaskPatch, controller: TasksController = Depends(get_controller)) -> dict:
    return await controller.patch_task(task_id, payload)


@router.delete("/{task_id}", description="Delete a task", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, controller: TasksController = Depends(get_controller)) -> None:
    return await controller.delete_task(task_id)
