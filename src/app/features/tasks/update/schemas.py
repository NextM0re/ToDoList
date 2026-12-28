from typing import Annotated, Self

from pydantic import MISSING, BaseModel, ConfigDict, Field, model_validator

from app.domain.enums.task_status import TaskStatus
from app.shared.validation import NonEmptyName, StrictIntId

TaskDescription = Annotated[str, Field(pattern=r"^[^\x00]*$")]


class UpdateTaskRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid", json_schema_extra={"minProperties": 1}
    )

    name: NonEmptyName | MISSING = MISSING
    description: TaskDescription | None | MISSING = MISSING
    category_id: StrictIntId | MISSING = MISSING
    status: TaskStatus | MISSING = MISSING

    @model_validator(mode="after")
    def require_changes(self) -> Self:
        """Requires at least one task field to be present."""
        if not self.model_fields_set:
            raise ValueError("Provide at least one task field")
        return self


class UpdateTaskResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int
    status: TaskStatus
