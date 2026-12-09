from pydantic import BaseModel, Field, conint, model_validator
from datetime import date


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    priority: conint(ge=1, le=5) | None = Field(default=None, alias="Priority")
    is_completed: bool = False
    due_date: date | None = None
    owner_id: int | None = Field(default=None, gt=0)


class TaskReplace(TaskCreate):
    pass


class TaskPatch(TaskCreate):
    title: str = Field(min_length=1, max_length=50)
    is_completed: bool | None = None

    @model_validator(mode="after")
    def at_least_one_filed(self) -> "TaskPatch":
        if not self.model_fields_set:
            raise ValueError("At least one field has to be provided")
        return self


class TaskFilters(BaseModel):
    is_completed: bool | None = None
    owner_id: int | None = Field(default=None, gt=0)
    min_priority: int | None = Field(default=None, ge=1, le=5)
    max_priority: int | None = Field(default=None, ge=1, le=5)
    title_contains: str | None = None
