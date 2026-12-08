from abc import ABC, abstractmethod
from dataclasses import dataclass
from urllib.parse import urlsplit

from sakievmis2hu.booru.base import Booru
from sakievmis2hu.booru.gelbooru import Gelbooru
from sakievmis2hu.exceptions import BooruNotSupported


class BooruResolver:
    def __init__(self, boorus: dict[str, Booru]):
        self._boorus = boorus

    def _get_hostname(self, link: str) -> str:
        return urlsplit(link).hostname or ""

    def resolve(self, link: str) -> Booru:
        hostname = self._get_hostname(link)

        try:
            return self._boorus[hostname]
        except KeyError:
            raise BooruNotSupported(link) from None
