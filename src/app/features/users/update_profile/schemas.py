from typing import Annotated, Self
from uuid import UUID

from pydantic import (
    MISSING,
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    model_validator,
)

ProfileName = Annotated[str, Field(pattern=r"^[^\x00]*$")]


class UpdateProfileRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid", json_schema_extra={"minProperties": 1}
    )

    email: EmailStr | MISSING = MISSING
    first_name: ProfileName | None | MISSING = MISSING
    last_name: ProfileName | None | MISSING = MISSING

    @model_validator(mode="after")
    def require_changes(self) -> Self:
        """Rejects empty updates. An explicit null counts as input."""
        if not self.model_fields_set:
            raise ValueError("Provide at least one profile field")
        return self


class UpdateProfileResponse(BaseModel):
    id: UUID
    email: str
    first_name: str | None
    last_name: str | None
