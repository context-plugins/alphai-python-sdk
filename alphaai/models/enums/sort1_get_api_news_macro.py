from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort1GetApiNewsMacro(str, Enum):
    """``published`` (default) is the reverse-chronological feed. ``ingested`` is delta-polling mode, with the same
    contract as on ``/api/news/``. Cursors are mode-specific: a cursor is only valid with the sort mode that issued it
    (a mismatch returns 400)."""

    PUBLISHED = "published"
    INGESTED = "ingested"

    __str__ = str.__str__


Sort1GetApiNewsMacroOrStr: TypeAlias = Annotated[Sort1GetApiNewsMacro | str, open_enum_validator(Sort1GetApiNewsMacro)]
