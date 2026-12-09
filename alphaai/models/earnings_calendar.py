from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel
from .earnings_calendar_item import EarningsCalendarItem, EarningsCalendarItemDict


class EarningsCalendar(SdkBaseModel):
    from_date: Date
    """First market day of the window."""

    to_date: Date
    """Last market day of the window, exclusive."""

    items: list[EarningsCalendarItem]


class EarningsCalendarDict(TypedDict):
    from_date: Date
    to_date: Date
    items: list[EarningsCalendarItemDict]
