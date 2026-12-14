from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRadarContextSummary(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusRadarContextSummaryOrStr: TypeAlias = Annotated[
    StatusRadarContextSummary | str, open_enum_validator(StatusRadarContextSummary)
]
