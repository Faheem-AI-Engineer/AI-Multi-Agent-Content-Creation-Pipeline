"""
Application settings and environment configuration.

Uses pydantic-settings for validation when available; falls back to os.getenv.
"""

import os
from functools import lru_cache
from typing import Optional

# Optional: use pydantic_settings for validation
try:
    from pydantic_settings import BaseSettings

    class Settings(BaseSettings):
        """Validated application settings from environment."""

        openai_api_key: str = ""
        tavily_api_key: str = ""
        langsmith_api_key: Optional[str] = None

        # Model configuration
        default_model: str = "gpt-4o-mini"
        supervisor_temperature: float = 0.0
        researcher_temperature: float = 0.3
        writer_temperature: float = 0.7
        editor_temperature: float = 0.3
        seo_temperature: float = 0.3

        # Search
        tavily_max_results: int = 5

        class Config:
            env_file = ".env"
            env_file_encoding = "utf-8"
            extra = "ignore"

    @lru_cache
    def get_settings() -> Settings:
        return Settings()

except ImportError:

    class Settings:
        """Fallback settings from os.environ."""

        def __init__(self):
            self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
            self.tavily_api_key = os.getenv("TAVILY_API_KEY", "")
            self.langsmith_api_key = os.getenv("LANGSMITH_API_KEY")
            self.default_model = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
            self.supervisor_temperature = float(os.getenv("SUPERVISOR_TEMPERATURE", "0"))
            self.researcher_temperature = float(os.getenv("RESEARCHER_TEMPERATURE", "0.3"))
            self.writer_temperature = float(os.getenv("WRITER_TEMPERATURE", "0.7"))
            self.editor_temperature = float(os.getenv("EDITOR_TEMPERATURE", "0.3"))
            self.seo_temperature = float(os.getenv("SEO_TEMPERATURE", "0.3"))
            self.tavily_max_results = int(os.getenv("TAVILY_MAX_RESULTS", "5"))

    _settings: Optional[Settings] = None

    def get_settings() -> Settings:
        global _settings
        if _settings is None:
            _settings = Settings()
        return _settings
