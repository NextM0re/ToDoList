from pydantic import BaseModel, ConfigDict, Field


class UpdateCategoryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str = Field(min_length=1, pattern=r"^[^\x00]*$")


class UpdateCategoryResponse(BaseModel):
    id: int
    name: str
