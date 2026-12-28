from pydantic import BaseModel, Field

from app.domain.enums.task_status import TaskStatus


class GetFilteredTasksRequest(BaseModel):
    category_ids: list[int] | None = None
    statuses: list[TaskStatus] | None = None
    cursor: int | None = None
    limit: int = Field(default=50, ge=1, le=50)


class GetTaskResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int
    status: TaskStatus


class GetFilteredTasksResponse(BaseModel):
    items: list[GetTaskResponse]
    next_cursor: int | None
