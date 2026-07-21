"""Application settings loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the API scaffold."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "RouteSense API"
    app_version: str = "0.0.0"
    api_env: str = "development"
    api_log_level: str = "info"

    gcp_project_id: str | None = None
    bq_dataset_analytics: str = "routesense_analytics"


@lru_cache
def get_settings() -> Settings:
    return Settings()
