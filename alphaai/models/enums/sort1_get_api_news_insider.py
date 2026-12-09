from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort1GetApiNewsInsider(str, Enum):
    """``published`` (default) is the reverse-chronological feed. ``ingested`` is delta-polling mode, with the same
    contract as on ``/api/news/``: rows in the order they became available, ascending, ``next_cursor`` always returned
    (empty ``results`` = caught up), and all other filters applied unchanged. Prefer it for watching insider activity —
    a Form 4 is filed days after the trade it reports, so a new event routinely lands below the newest page of the
    publish-ordered feed and a poller reading only the head misses it. Cursors are mode-specific: a cursor is only valid
    with the sort mode that issued it (a mismatch returns 400)."""

    PUBLISHED = "published"
    INGESTED = "ingested"

    __str__ = str.__str__


Sort1GetApiNewsInsiderOrStr: TypeAlias = Annotated[
    Sort1GetApiNewsInsider | str, open_enum_validator(Sort1GetApiNewsInsider)
]
