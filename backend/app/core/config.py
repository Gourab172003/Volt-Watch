from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    APP_NAME: str = "Volt-Watch API"
    APP_ENV: str = "dev"
    SECRET_KEY: str = Field(default="change_me_super_secret")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 8

    DATABASE_URL: str = "sqlite:///./voltwatch.db"

    class Config:
        env_file = ".env"

settings = Settings()