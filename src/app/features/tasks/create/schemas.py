from pydantic import BaseModel, ConfigDict, Field

from app.domain.enums.task_status import TaskStatus
from app.shared.validation import NonEmptyName, StrictIntId


class CreateTaskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyName
    description: str | None = Field(default=None, pattern=r"^[^\x00]*$")
    category_id: StrictIntId | None = None


class CreateTaskResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int
    status: TaskStatus
