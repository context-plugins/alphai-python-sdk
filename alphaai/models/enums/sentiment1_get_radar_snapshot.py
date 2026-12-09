from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sentiment1GetRadarSnapshot(str, Enum):
    """all, positive (>0.15), negative (<-0.15), mixed (inclusive -0.15 through 0.15). Null metrics match only all."""

    ALL = "all"
    POSITIVE = "positive"
    NEGATIVE = "negative"
    MIXED = "mixed"

    __str__ = str.__str__


Sentiment1GetRadarSnapshotOrStr: TypeAlias = Annotated[
    Sentiment1GetRadarSnapshot | str, open_enum_validator(Sentiment1GetRadarSnapshot)
]
