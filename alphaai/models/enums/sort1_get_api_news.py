from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort1GetApiNews(str, Enum):
    """``published`` (default) is the reverse-chronological feed. ``ingested`` is delta-polling mode: rows in the order
    they became available, ascending, with ``next_cursor`` always returned (empty ``results`` = caught up) — see the
    endpoint description. All other filters apply unchanged in both modes. Cursors are mode-specific: a cursor is only
    valid with the sort mode that issued it (a mismatch returns 400)."""

    PUBLISHED = "published"
    INGESTED = "ingested"

    __str__ = str.__str__


Sort1GetApiNewsOrStr: TypeAlias = Annotated[Sort1GetApiNews | str, open_enum_validator(Sort1GetApiNews)]
