from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel
from .enums.role import RoleOrStr


class ClusterBuyer(SdkBaseModel):
    name: str
    title: str
    is_officer: bool
    is_director: bool
    is_ten_percent_owner: bool
    role: RoleOrStr
    reason: Any
    duplicate_of: str | None
    fills: int
    usd: str | None
    """Sum of this buyer's priced fills (decimal string)."""

    first_date: Date
    last_date: Date
    news_uids: list[str]
    """The ``uid``s of the insider news rows fronting this buyer's filings — fetch ``/api/news/{uid}/`` for the
    event."""


class ClusterBuyerDict(TypedDict):
    name: str
    title: str
    is_officer: bool
    is_director: bool
    is_ten_percent_owner: bool
    role: RoleOrStr
    reason: Any
    duplicate_of: str | None
    fills: int
    usd: str | None
    first_date: Date
    last_date: Date
    news_uids: list[str]
