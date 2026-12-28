from pydantic import BaseModel, SecretStr


class LogoutRequest(BaseModel):
    refresh_token: SecretStr
