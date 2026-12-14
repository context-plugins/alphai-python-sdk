from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRadarTickerContext(str, Enum):
    AVAILABLE = "available"
    UNSUPPORTED = "unsupported"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusRadarTickerContextOrStr: TypeAlias = Annotated[
    StatusRadarTickerContext | str, open_enum_validator(StatusRadarTickerContext)
]
