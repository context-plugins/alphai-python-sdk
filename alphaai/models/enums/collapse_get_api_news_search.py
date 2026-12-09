from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CollapseGetApiNewsSearch(str, Enum):
    """``story`` collapses coverage of one event to its best-ranked article, with ``story_id``, ``sources_count`` and
    ``sources`` on each item."""

    STORY = "story"

    __str__ = str.__str__


CollapseGetApiNewsSearchOrStr: TypeAlias = Annotated[
    CollapseGetApiNewsSearch | str, open_enum_validator(CollapseGetApiNewsSearch)
]
