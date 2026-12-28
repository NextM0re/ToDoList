from pydantic import BaseModel, SecretStr

from ..validation import NewPassword


class ChangePasswordRequest(BaseModel):
    current_password: SecretStr
    new_password: NewPassword
