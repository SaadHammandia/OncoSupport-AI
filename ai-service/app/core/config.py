
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "OncoSupport AI"
    app_env: str = "development"
    app_version: str = "0.1.0"

    api_prefix: str = "/api/v1"

    database_url: str = (
        "postgresql://oncosupport:CHANGE_ME"
        "@localhost:5432/oncosupport"
    )

    qdrant_url: str = "http://localhost:6333"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
