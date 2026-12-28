from pydantic import BaseModel, EmailStr

from ..validation import NewPassword


class RegisterRequest(BaseModel):
    email: EmailStr
    password: NewPassword
