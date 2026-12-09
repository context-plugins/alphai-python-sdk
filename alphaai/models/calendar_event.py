from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.event_key import EventKeyOrStr
from .enums.importance import ImportanceOrStr
from .enums.news_category import NewsCategoryOrStr
from .enums.phase import PhaseOrStr
from .enums.schedule_basis import ScheduleBasisOrStr
from .enums.schedule_status import ScheduleStatusOrStr


class CalendarEvent(SdkBaseModel):
    """One scheduled occurrence of a US macro release. ``uid`` is a stable, opaque occurrence id — reschedules update
    the row in place, so the uid is safe to store and link. ``phase`` is computed against request time and only says
    whether the scheduled moment passed; check ``schedule_status`` first (a ``cancelled`` row's phase is
    meaningless)."""

    uid: Optional[str] = UNSET
    event_key: Optional[EventKeyOrStr] = UNSET
    title: Optional[str] = UNSET
    reference_period: Optional[str] = UNSET
    """What the release covers, machine-readable: a month (``2026-07``), a quarter (``2026-Q2``), or — for weekly claims
    — the reference week-ending Saturday (``2026-07-25``)."""

    release_stage: OptionalNullable[str] = UNSET
    """GDP only — ``advance``, ``second`` or ``third``; null elsewhere."""

    scheduled_at: Optional[RFC3339DateTime] = UNSET
    """Official release moment (UTC; 08:30 / 10:00 / 14:00 ET converted)."""

    phase: Optional[PhaseOrStr] = UNSET
    schedule_status: Optional[ScheduleStatusOrStr] = UNSET
    schedule_basis: Optional[ScheduleBasisOrStr] = UNSET
    importance: Optional[ImportanceOrStr] = UNSET
    category: Optional[NewsCategoryOrStr] = UNSET
    country: Optional[str] = UNSET
    source_url: Optional[str] = UNSET
    """The agency's own schedule page for the series."""

    press_conference_at: OptionalNullable[RFC3339DateTime] = UNSET
    """FOMC decisions only — the 14:30 ET press conference; null elsewhere."""

    has_sep: Optional[bool] = UNSET
    """FOMC decisions only — true when the meeting carries a Summary of Economic Projections (the "dot plot")."""


class CalendarEventDict(TypedDict):
    uid: NotRequired[str]
    event_key: NotRequired[EventKeyOrStr]
    title: NotRequired[str]
    reference_period: NotRequired[str]
    release_stage: NotRequired[str | None]
    scheduled_at: NotRequired[RFC3339DateTime]
    phase: NotRequired[PhaseOrStr]
    schedule_status: NotRequired[ScheduleStatusOrStr]
    schedule_basis: NotRequired[ScheduleBasisOrStr]
    importance: NotRequired[ImportanceOrStr]
    category: NotRequired[NewsCategoryOrStr]
    country: NotRequired[str]
    source_url: NotRequired[str]
    press_conference_at: NotRequired[RFC3339DateTime | None]
    has_sep: NotRequired[bool]
