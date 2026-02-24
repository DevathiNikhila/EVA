"""Application configuration."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Load from environment or .env."""

    app_name: str = "EVA"
    debug: bool = False

    # CORS - allow React dev server
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    # AI (set in .env when ready)
    openai_api_key: str | None = None

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
