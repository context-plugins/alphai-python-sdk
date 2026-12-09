from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CollapseGetApiNews(str, Enum):
    """``story`` collapses coverage of one event to a single representative row (the story root): syndicated reprints
    and independently written articles about the same event, matched on headline and lead similarity. Populates the
    ``story_id``, ``sources_count`` and ``sources`` fields on each item. Omit for the full feed (every article, story
    fields ``null``). Only ``story`` is accepted; any other value returns 400. Note: row-level filters (``symbol``,
    ``category``, ``min_relevance``) apply to the story's representative root, so a story whose root does not match the
    filter is omitted entirely. The root is the best copy the enricher has seen: a later copy that outscores a weak root
    (one below 7) takes the root over, so a story's ``story_id`` and its place in the feed can move once to that copy; a
    root at 7 or above is never replaced. An 8-K that carries a press release as its exhibit is a member of that
    release's story (same issuer, the release's headline inside the filing, within 3 hours) when the release itself
    scores at or above the feed floor, so with ``source_type=sec_form8k`` a collapsed feed omits such filings — read
    them uncollapsed. A filing whose release scored below the floor stays its own story."""

    STORY = "story"

    __str__ = str.__str__


CollapseGetApiNewsOrStr: TypeAlias = Annotated[CollapseGetApiNews | str, open_enum_validator(CollapseGetApiNews)]
