import logging
import threading

import telebot
from telebot.types import Message
from telebot.util import extract_arguments

from sakievmis2hu.booru import BooruResolver
from sakievmis2hu.types import Post
from sakievmis2hu.utils import format_caption_from_post

logger = logging.getLogger(__name__)


class TelegramBot:
    def __init__(
        self,
        bot_token: str,
        channel_id: int,
        administrator_identifier: str,
        booru_resolver: BooruResolver,
    ):
        self._bot = telebot.TeleBot(bot_token)
        self.channel_id = channel_id
        self.booru_resolver = booru_resolver
        self.administrator_identifier = administrator_identifier

        self._bot.register_message_handler(self._handle_post, commands=["post"])

        self._is_started = False

    def _get_user_identifier(self, message: Message):
        logger.debug("Getting user identifier")

        user = message.from_user
        identifier = None

        if user is None:
            return identifier
        elif user.username:
            identifier = user.username
        else:
            identifier = user.id

        logger.debug(f"User identifier is '{identifier}'")

        return identifier

    def _handle_post(self, message: Message):
        user_identifier = self._get_user_identifier(message)
        if not (str(user_identifier) == self.administrator_identifier):
            self._send_error(message, "You are not permitted to use this bot!")
            return

        args = extract_arguments(message.text or "") or ""
        if args == "":
            self._send_error(message, "There's not arguments in your message.")
            self._reply(message, "Usage: /post <link-to-booru-site>")
            return

        booru = self.booru_resolver.resolve(args)
        if booru is None:
            self._send_error(message, "Couldn't resolve a booru!")
            return

        post = booru.get_post_from_link(args)
        if post is None:
            self._send_error(message, "Couldn't get a post from link!")
            return

        self._send_post(post)

    def _send_post(self, post: Post):
        logger.debug(f"Sending post")

        self._bot.send_photo(
            chat_id=self.channel_id,
            photo=post.photo_bytes,
            caption=format_caption_from_post(post),
            parse_mode="HTML",
        )

    def _send_error(self, message: Message, error_msg: str):
        logger.info(f"Sending error: '{error_msg}'")
        self._bot.reply_to(message, f"Error: {error_msg}")

    def _reply(self, message: Message, msg: str):
        logger.debug(f"Replying with message: '{msg}'")
        self._bot.reply_to(message, msg)

    def start(self):
        logger.info(f"Starting the bot...")
        if not self._is_started:
            threading.Thread(target=self._bot.infinity_polling, daemon=False).start()
