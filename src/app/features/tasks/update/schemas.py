from typing import Annotated, Self

from pydantic import MISSING, BaseModel, ConfigDict, Field, StringConstraints, model_validator

from app.domain.enums.task_status import TaskStatus


TaskName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, pattern=r"^[^\x00]*$")]
TaskDescription = Annotated[str, Field(pattern=r"^[^\x00]*$")]


class UpdateTaskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", json_schema_extra={"minProperties": 1})

    name: TaskName | MISSING = MISSING
    description: TaskDescription | None | MISSING = MISSING
    category_id: int | MISSING = MISSING
    status: TaskStatus | MISSING = MISSING

    @model_validator(mode="after")
    def require_changes(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("Provide at least one task field")
        return self


class UpdateTaskResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int
    status: TaskStatus
