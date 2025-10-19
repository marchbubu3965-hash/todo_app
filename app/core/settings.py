# app/core/settings.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SA_SECRET_KEY: str

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

