from pydantic import BaseModel, Field

from app.domain.enums.task_status import TaskStatus
from app.shared.validation import IntId


class GetFilteredTasksRequest(BaseModel):
    category_ids: list[IntId] | None = None
    statuses: list[TaskStatus] | None = None
    cursor: IntId | None = None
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
