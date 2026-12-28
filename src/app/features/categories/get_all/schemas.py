from pydantic import BaseModel


class GetCategoryResponse(BaseModel):
    id: int
    name: str
    is_default: bool
