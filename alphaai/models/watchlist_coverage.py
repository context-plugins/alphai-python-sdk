from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WatchlistCoverage(SdkBaseModel):
    no_recent_news: Optional[list[str]] = UNSET
    not_in_snapshot: Optional[list[str]] = UNSET


class WatchlistCoverageDict(TypedDict):
    no_recent_news: NotRequired[list[str]]
    not_in_snapshot: NotRequired[list[str]]
