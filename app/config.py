from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "LLM Gateway"
    groq_api_key: str = ""
    database_url: str = "postgresql+asyncpg://gateway:gateway@localhost:5432/gateway"


settings = Settings()