from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeGetRadarSnapshot(str, Enum):
    """market scans all tickers without a tier ticker cap. watchlist requires authentication and reads only the caller's
    existing saved symbols, matched exactly. An empty list returns no results. Existing watchlist entitlements apply
    (default Free 10, Basic/Pro unlimited); no separate Radar allowance."""

    MARKET = "market"
    WATCHLIST = "watchlist"

    __str__ = str.__str__


ScopeGetRadarSnapshotOrStr: TypeAlias = Annotated[
    ScopeGetRadarSnapshot | str, open_enum_validator(ScopeGetRadarSnapshot)
]
