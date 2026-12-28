from pydantic import BaseModel, Field, SecretStr


class RefreshRequest(BaseModel):
    refresh_token: SecretStr


class RefreshResponse(BaseModel):
    access_token: str = Field(repr=False)
    refresh_token: str = Field(repr=False)
