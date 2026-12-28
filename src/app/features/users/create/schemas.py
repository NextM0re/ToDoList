from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, SecretStr


class CreateUserRequest(BaseModel):
    email: EmailStr
    password: SecretStr = Field(min_length=8)


class CreateUserResponse(BaseModel):
    id: UUID
    email: str
    is_active: bool
    created_at: datetime