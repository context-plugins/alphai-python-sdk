from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketGetRadarSnapshot(str, Enum):
    """Filter within the selected scope; international includes all intl:* markets."""

    ALL = "all"
    US_EQUITY = "us_equity"
    CRYPTO = "crypto"
    INTERNATIONAL = "international"

    __str__ = str.__str__


MarketGetRadarSnapshotOrStr: TypeAlias = Annotated[
    MarketGetRadarSnapshot | str, open_enum_validator(MarketGetRadarSnapshot)
]
