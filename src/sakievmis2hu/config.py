import os
from dataclasses import dataclass


@dataclass
class Config:
    # Telegram Bot variables
    BOT_TOKEN: str | None = os.getenv("BOT_TOKEN") or None
    BOT_CHANNEL_ID: str | None = os.getenv("BOT_CHANNEL_ID") or None
    ADMIN_USERNAME: str | None = os.getenv("ADMIN_USERNAME") or None

    # Gelbooru API
    GELBOORU_API_KEY: str | None = os.getenv("GELBOORU_API_KEY") or None
    GELBOORU_USER_ID: str | None = os.getenv("GELBOORU_USER_ID") or None


config = Config()
