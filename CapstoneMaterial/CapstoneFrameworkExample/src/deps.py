from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8")

    ai_model: str = Field(alias="AI_MODEL")
    ai_model_fast: str = Field(alias="AI_MODEL_FAST")
    ai_model_capable: str = Field(alias="AI_MODEL_CAPABLE")
    api_key: str = Field(alias="API_KEY")
    database_url: str = Field(alias="DATABASE_URL")
    min_confidence: float = Field(alias="MIN_CONFIDENCE", default=0.65)


def get_settings() -> Settings:
    return Settings()
