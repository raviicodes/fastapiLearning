


from typing import Literal

from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings configuration.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="PULSEDESK_",
        extra="ignore"
        )
    environment : Literal["dev", "prod","local"] = "local"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    database_url : PostgresDsn 
    db_pool_size: int = Field(default=5, ge=1, le=15)
    db_max_overflow: int =Field(default=5,ge=0,le=10)
    cors_origins: list[str]
    


