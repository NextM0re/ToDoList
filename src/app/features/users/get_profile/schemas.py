from uuid import UUID

from pydantic import BaseModel


class GetProfileResponse(BaseModel):
    id: UUID
    email: str
    first_name: str | None
    last_name: str | None
