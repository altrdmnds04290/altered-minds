from functools import lru_cache
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    app_name: str = "HighVibe API"
    environment: str = Field(default="development", alias="ENVIRONMENT")
    database_url: str = Field(default="sqlite+aiosqlite:///./highvibe.db", alias="DATABASE_URL")
    stripe_api_key: str = Field(default="sk_test_placeholder", alias="STRIPE_API_KEY")
    rag_endpoint: str = Field(default="http://localhost:11434/query", alias="RAG_ENDPOINT")

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'


@lru_cache()
def get_settings() -> Settings:
    return Settings()
