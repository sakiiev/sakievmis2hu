import logging

from sakievmis2hu.booru import BooruResolver
from sakievmis2hu.booru.base import Booru
from sakievmis2hu.booru.gelbooru import Gelbooru
from sakievmis2hu.bot import TelegramBot
from sakievmis2hu.config import config
from sakievmis2hu.exceptions import MissingCredentialsError

logging.basicConfig(
    level=config.LOG_LEVEL,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)

boorus: dict[str, Booru] = {}


if config.GELBOORU_API_KEY is not None and config.GELBOORU_USER_ID is not None:
    gelbooru = Gelbooru(config.GELBOORU_API_KEY, config.GELBOORU_USER_ID)
    boorus["gelbooru.com"] = gelbooru
else:
    logger.warning("No Credentials for Gelbooru. Skipping...")

booru_resolver = BooruResolver(boorus)


def main() -> None:
    if not (config.BOT_CHANNEL_ID and config.BOT_TOKEN and config.ADMIN_USERNAME):
        raise MissingCredentialsError("Credentials for Telegram is required!")

    bot = TelegramBot(
        config.BOT_TOKEN,
        int(config.BOT_CHANNEL_ID),
        config.ADMIN_USERNAME,
        booru_resolver,
    ).start()
