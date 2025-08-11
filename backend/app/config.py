from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRES_MINUTES: int = 7 * 24 * 60

    REDDIT_CLIENT_ID: str
    REDDIT_CLIENT_SECRET: str
    REDDIT_USERNAME: str
    REDDIT_PASSWORD: str
    REDDIT_USER_AGENT: str = "private-dashboard-bot/0.1"

    SUBREDDITS: str = ""
    MIN_DELAY_SECONDS: int = 15
    MAX_DELAY_SECONDS: int = 120
    SKIP_PROBABILITY: float = 0.2
    POST_PROBABILITY: float = 0.05
    RATE_LIMIT_PER_MINUTE: int = 60

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()  # type: ignore
