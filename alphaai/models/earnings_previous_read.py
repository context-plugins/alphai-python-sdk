from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class EarningsPreviousRead(SdkBaseModel):
    fiscal_period: str
    """The period that report covered."""

    published_at: RFC3339DateTime
    verdict: OptionalNullable[str] = UNSET
    """Our read's verdict on that report."""

    guidance: Optional[Any] = UNSET
    what_to_watch: list[str]


class EarningsPreviousReadDict(TypedDict):
    fiscal_period: str
    published_at: RFC3339DateTime
    verdict: NotRequired[str | None]
    guidance: NotRequired[Any]
    what_to_watch: list[str]
