from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class EarningsReportRead(SdkBaseModel):
    uid: str
    """Article uid of the filing."""

    ticker: str
    """The listing the read is filed under; ``/api/symbols/{ticker}/earnings/`` holds it."""

    fiscal_period: str
    """The period the report covers."""

    published_at: RFC3339DateTime
    verdict: OptionalNullable[str] = UNSET
    """Our read's verdict on the report."""


class EarningsReportReadDict(TypedDict):
    uid: str
    ticker: str
    fiscal_period: str
    published_at: RFC3339DateTime
    verdict: NotRequired[str | None]
