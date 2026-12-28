from pydantic import BaseModel, ConfigDict, Field

from app.shared.validation import NonEmptyName


class CreateCategoryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyName = Field(max_length=255)


class CreateCategoryResponse(BaseModel):
    id: int
    name: str
