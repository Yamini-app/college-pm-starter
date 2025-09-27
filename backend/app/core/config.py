
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Defaults are OK for local dev with docker-compose
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@db:5432/college_pm"
    JWT_SECRET: str = "dev-secret-change"
    JWT_ALGORITHM: str = "HS256"
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
