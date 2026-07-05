"""
KnowinglyX OS
Configuration Management

This module is the single source of truth for application settings.
Environment variables are loaded from the project root `.env` file.

Do not read os.environ directly anywhere else in the project.
"""

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Project Root
#
# apps/api/app/core/config.py
#                ↑
# parents[4] -> KnowinglyX-OS/
#
ROOT_DIR = Path(__file__).resolve().parents[4]


class Settings(BaseSettings):
    """
    Application Settings
    """

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --------------------------------------------------
    # Application
    # --------------------------------------------------

    APP_NAME: str = "KnowinglyX OS"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # --------------------------------------------------
    # Database
    # --------------------------------------------------

    DATABASE_URL: str = Field(
        default="sqlite:///storage/knowinglyx.db"
    )

    # --------------------------------------------------
    # Ollama
    # --------------------------------------------------

    OLLAMA_URL: str = "http://localhost:11434"
    DEFAULT_MODEL: str = "qwen3:8b"

    # --------------------------------------------------
    # Gemini
    # --------------------------------------------------

    GEMINI_API_KEY: str = ""

    # --------------------------------------------------
    # Security
    # --------------------------------------------------

    SECRET_KEY: str = "CHANGE_THIS_BEFORE_PRODUCTION"

    # --------------------------------------------------
    # Logging
    # --------------------------------------------------

    LOG_LEVEL: str = "INFO"

    @property
    def is_development(self) -> bool:
        return self.APP_ENV.lower() == "development"

    @property
    def is_production(self) -> bool:
        return self.APP_ENV.lower() == "production"

    @property
    def is_testing(self) -> bool:
        return self.APP_ENV.lower() == "testing"


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance.
    """

    return Settings()


settings = get_settings()