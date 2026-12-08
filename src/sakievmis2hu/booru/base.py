from abc import ABC, abstractmethod

from sakievmis2hu.types import Post


class Booru(ABC):
    _name: str

    @abstractmethod
    def get_post_from_link(self, link: str) -> Post | None: ...
