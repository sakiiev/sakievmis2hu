from dataclasses import dataclass


@dataclass
class Post:
    source_link: str
    photo_bytes: bytes
    category_tags: list[str]
    character_tags: list[str]
