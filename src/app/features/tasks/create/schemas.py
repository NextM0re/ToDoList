from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from app.domain.enums.task_status import TaskStatus


class CreateTaskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, pattern=r"^[^\x00]*$")]
    description: str | None = Field(default=None, pattern=r"^[^\x00]*$")
    category_id: int | None = None


class CreateTaskResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int
    status: TaskStatus
