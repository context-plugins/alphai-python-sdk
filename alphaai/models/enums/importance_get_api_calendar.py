from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportanceGetApiCalendar(str, Enum):
    """Narrow by importance tier."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    __str__ = str.__str__


ImportanceGetApiCalendarOrStr: TypeAlias = Annotated[
    ImportanceGetApiCalendar | str, open_enum_validator(ImportanceGetApiCalendar)
]
