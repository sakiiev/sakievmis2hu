from sakievmis2hu.characters import TOUHOU_CHARACTERS_TAGS
from sakievmis2hu.types import Post


def filter_character_tags(tags: list[str]) -> list[str]:
    character_tags: list[str] = []

    for tag in tags:
        if tag in TOUHOU_CHARACTERS_TAGS:
            character_tags.append(tag)

    return character_tags


def format_caption_from_post(post: Post):
    formatted_category_tags: str = " ".join(
        [f"#{category}" for category in post.category_tags]
    )
    formatted_character_tags: str = " ".join(
        [f"#{character}" for character in post.character_tags]
    )

    return (
        f"<a href='{post.source_link}'>сурс</a>\n\n"
        f"{formatted_category_tags}\n\n"
        f"персонажи:\n"
        f"{formatted_character_tags}"
    )
