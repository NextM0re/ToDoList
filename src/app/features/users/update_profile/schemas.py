from typing import Annotated, Self

from pydantic import MISSING, BaseModel, ConfigDict, EmailStr, Field, model_validator


ProfileName = Annotated[str, Field(pattern=r"^[^\x00]*$")]


class UpdateProfileRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", json_schema_extra={"minProperties": 1})

    email: EmailStr | MISSING = MISSING
    first_name: ProfileName | None | MISSING = MISSING
    last_name: ProfileName | None | MISSING = MISSING

    @model_validator(mode="after")
    def require_changes(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("Provide at least one profile field")
        return self
