from pydantic import BaseModel, ConfigDict

from app.shared.validation import NonEmptyName


class CreateCategoryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyName


class CreateCategoryResponse(BaseModel):
    id: int
    name: str
