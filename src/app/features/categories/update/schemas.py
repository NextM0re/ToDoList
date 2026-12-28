from pydantic import BaseModel, ConfigDict

from app.shared.validation import NonEmptyName


class UpdateCategoryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyName


class UpdateCategoryResponse(BaseModel):
    id: int
    name: str
