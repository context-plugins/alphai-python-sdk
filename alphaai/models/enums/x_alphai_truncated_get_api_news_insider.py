from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAlphaiTruncatedGetApiNewsInsider(str, Enum):
    """``format=csv`` only. Why the file ended: ``row_cap`` (more rows exist; continue with ``X-Alphai-Next-Cursor``),
    ``archive_horizon`` (the walk reached your plan's archive depth), or ``false`` (the file holds everything the
    filters select)."""

    ROW_CAP = "row_cap"
    ARCHIVE_HORIZON = "archive_horizon"
    FALSE = "false"

    __str__ = str.__str__


XAlphaiTruncatedGetApiNewsInsiderOrStr: TypeAlias = Annotated[
    XAlphaiTruncatedGetApiNewsInsider | str, open_enum_validator(XAlphaiTruncatedGetApiNewsInsider)
]
