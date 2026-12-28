from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, SecretStr


class RegisterRequest(BaseModel):
    email: EmailStr
    password: SecretStr = Field(min_length=8)


class RegisterResponse(BaseModel):
    id: UUID
    email: str
    is_active: bool
    created_at: datetime
