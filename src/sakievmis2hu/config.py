import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO").upper()

    # Telegram Bot variables
    BOT_TOKEN: str | None = os.getenv("BOT_TOKEN")
    BOT_CHANNEL_ID: str | None = os.getenv("BOT_CHANNEL_ID")
    ADMIN_USERNAME: str | None = os.getenv("ADMIN_USERNAME")

    # Gelbooru API
    GELBOORU_API_KEY: str | None = os.getenv("GELBOORU_API_KEY")
    GELBOORU_USER_ID: str | None = os.getenv("GELBOORU_USER_ID")


config = Config()
