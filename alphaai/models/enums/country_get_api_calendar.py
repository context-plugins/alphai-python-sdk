from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CountryGetApiCalendar(str, Enum):
    """v1 covers US releases only."""

    US = "US"

    __str__ = str.__str__


CountryGetApiCalendarOrStr: TypeAlias = Annotated[
    CountryGetApiCalendar | str, open_enum_validator(CountryGetApiCalendar)
]
