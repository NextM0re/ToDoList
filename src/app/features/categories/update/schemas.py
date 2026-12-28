from pydantic import BaseModel, ConfigDict, Field

from app.shared.validation import NonEmptyName


class UpdateCategoryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyName = Field(max_length=255)


class UpdateCategoryResponse(BaseModel):
    id: int
    name: str
