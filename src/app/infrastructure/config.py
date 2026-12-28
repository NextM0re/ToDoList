from pydantic import Field, PositiveInt, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="docker/postgres/.env",
        env_file_depth=2,
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    db_host: str
    db_port: int
    postgres_db: str
    db_user: str
    db_password: SecretStr


db = DatabaseSettings.settings_cached()

database_url = URL.create(
    "postgresql+asyncpg",
    host=db.db_host,
    port=db.db_port,
    database=db.postgres_db,
    username=db.db_user,
    password=db.db_password.get_secret_value(),
)


class TokenSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_depth=2,
        extra="ignore",
        hide_input_in_errors=True,
    )

    jwt_secret: SecretStr = Field(min_length=32)
    jwt_access_token_expire_minutes: PositiveInt
    refresh_token_expire_days: PositiveInt
