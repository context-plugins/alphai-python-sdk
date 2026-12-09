from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class EarningsCalendarItem(SdkBaseModel):
    ticker: str
    listings: list[str]
    """Sorted supported listings of this issuer, including ticker. Independent of the ticker filter; use these to match
    watchlist entries and deduplicate a report across batches. report_read.ticker still identifies the listing holding
    the read."""

    company: str
    sector: OptionalNullable[str] = UNSET
    report_date: Date
    """New York market day: the date the source holds or, once we hold a read of the report, the day its filing
    landed."""

    session: Optional[Any] = UNSET
    status: StatusOrStr
    reported_at: OptionalNullable[RFC3339DateTime] = UNSET
    """SEC acceptance time of the filing, once it has landed."""

    previous_read: Optional[Any] = UNSET
    report_read: Optional[Any] = UNSET


class EarningsCalendarItemDict(TypedDict):
    ticker: str
    listings: list[str]
    company: str
    sector: NotRequired[str | None]
    report_date: Date
    session: NotRequired[Any]
    status: StatusOrStr
    reported_at: NotRequired[RFC3339DateTime | None]
    previous_read: NotRequired[Any]
    report_read: NotRequired[Any]
