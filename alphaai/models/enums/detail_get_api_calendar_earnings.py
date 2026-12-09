from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailGetApiCalendarEarnings(str, Enum):
    """``full`` adds ``previous_read`` and ``report_read`` to each row."""

    COMPACT = "compact"
    FULL = "full"

    __str__ = str.__str__


DetailGetApiCalendarEarningsOrStr: TypeAlias = Annotated[
    DetailGetApiCalendarEarnings | str, open_enum_validator(DetailGetApiCalendarEarnings)
]
