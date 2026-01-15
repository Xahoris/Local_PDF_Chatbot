"""Configuration settings for PDF Chatbot."""


from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    openai_api_key: str
    model_name: str = "gpt-4o-mini"
    max_pdf_chars: int = 50000

    class Config:
        env_file = ".env"
        case_sensitive = False


def get_settings() -> Settings:
    """Load and return application settings."""
    return Settings()
