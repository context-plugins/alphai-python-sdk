from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .analysis import Analysis, AnalysisDict
from .enums.source_type1 import SourceType1OrStr


class TickerEarningsReport(SdkBaseModel):
    """One published AlphAI earnings read in a ticker's history."""

    uid: str
    """Article uid; the same read is served inline by /api/news/{uid}/."""

    time_published: RFC3339DateTime
    title: str
    """The filing's own title."""

    source_type: SourceType1OrStr
    ticker: str
    """The share class the filing was actually made under, which is not always the one requested — SEC-sourced rows tag
    one class per issuer, so a GOOGL request carries reads filed under GOOG."""

    fiscal_period: str
    analysis: Analysis


class TickerEarningsReportDict(TypedDict):
    uid: str
    time_published: RFC3339DateTime
    title: str
    source_type: SourceType1OrStr
    ticker: str
    fiscal_period: str
    analysis: AnalysisDict
