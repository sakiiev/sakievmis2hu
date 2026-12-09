import json
import logging
import urllib.parse

import requests

from sakievmis2hu.booru.base import Booru
from sakievmis2hu.exceptions import BooruRequestError
from sakievmis2hu.types import Post
from sakievmis2hu.utils import filter_character_tags

logger = logging.getLogger(__name__)


class Gelbooru(Booru):
    _name = "Gelbooru"

    def __init__(self, API_KEY: str, USER_ID: str):
        self.API_KEY = API_KEY
        self.USER_ID = USER_ID

        self.BASE_URL: str = (
            f"https://gelbooru.com/index.php?page=dapi"
            f"&api_key={self.API_KEY}"
            f"&user_id={self.USER_ID}"
        )

    def _make_request(self, suffix: str) -> requests.Response:
        return requests.get(self.BASE_URL + suffix)

    def _fetch_post(self, post_id: int) -> dict | None:
        logger.debug(f"Fetching post with id '{post_id}'")

        suffix: str = f"&s=post&q=index&json=1&id={post_id}"
        data: dict = self._make_request(suffix).json()

        logger.debug(f"Got the post with data '{data}'")

        return data or None

    def _fetch_image(self, image_url: str) -> bytes:
        logger.debug(f"Downloading image with url '{image_url}'")

        session = requests.Session()
        # For some reason you need to be refered to get images instead of html pages
        session.headers.update({"referer": "https://gelbooru.com/"})
        image: bytes = session.get(image_url).content

        return image

    def _get_image_url_from_post(self, raw_post: dict) -> str | None:
        image_url: str | None = None

        if raw_post.get("file_url", "") != "":
            image_url = raw_post["file_url"]
        if raw_post.get("sample_url", "") != "":
            image_url = raw_post["sample_url"]

        logger.debug(f"Getting an image link from post: '{image_url}'")

        return image_url

    def _get_id_from_link(self, link: str) -> int | None:
        logger.debug(f"Getting id from link '{link}'")

        query: str = urllib.parse.urlparse(link).query
        parameters: dict = urllib.parse.parse_qs(query)

        post_id: int | None = None

        if "id" in parameters:
            post_id = parameters["id"][0]
        else:
            raise BooruRequestError(f"{self._name}: No id in link '{link}'!")

        return post_id

    def _get_post_by_id(self, post_id: int) -> Post | None:
        raw_post: dict | None = self._fetch_post(post_id)
        if raw_post is None or not raw_post.get("post"):
            raise BooruRequestError(f"Couldn't fetch a post")
            return

        post = raw_post["post"][0]

        image_url: str | None = self._get_image_url_from_post(post)
        if image_url is None:
            raise BooruRequestError(f"Couldn't get an image link from post")

        raw_image: bytes = self._fetch_image(image_url)
        if raw_image is None:
            raise BooruRequestError(f"Couldn't fetch an image")
            return

        tags: list[str] = post["tags"].split(" ")
        source_link: str = post["source"]

        return Post(
            source_link=source_link,
            category_tags=["art"],
            character_tags=filter_character_tags(tags),
            photo_bytes=raw_image,
        )

    def get_post_from_link(self, link: str) -> Post | None:
        id: int | None = self._get_id_from_link(link)
        if id is None:
            return

        post: Post | None = self._get_post_by_id(id)
        if post is None:
            return

        return post
