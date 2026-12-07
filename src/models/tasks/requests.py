from pydantic import BaseModel
from datetime import date


class TaskCreate(BaseModel):
    title: str
    priority: int | None = None
    is_completed: bool = False
    due_date: date | None = None
    owner_id: int | None = None


class TaskReplace(TaskCreate):
    pass


class TaskPatch(TaskCreate):
    title: str | None = None
    is_completed: bool | None = None
