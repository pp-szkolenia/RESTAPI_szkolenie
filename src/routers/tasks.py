from fastapi import APIRouter, status, Depends

from models import TaskCreate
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
