from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason2 import Reason2OrStr
from .enums.status11 import Status11OrStr
from .radar_cluster_context import RadarClusterContext, RadarClusterContextDict
from .radar_filing_context import RadarFilingContext, RadarFilingContextDict


class EventContext(SdkBaseModel):
    ticker: Optional[str] = UNSET
    cik: Optional[int] = UNSET
    status: Optional[Status11OrStr] = UNSET
    reason: Optional[Reason2OrStr] = UNSET
    filings_count: Optional[int] = UNSET
    filings: Optional[list[RadarFilingContext]] = UNSET
    cluster_buys_count: Optional[int] = UNSET
    cluster_buys: Optional[list[RadarClusterContext]] = UNSET


class EventContextDict(TypedDict):
    ticker: NotRequired[str]
    cik: NotRequired[int]
    status: NotRequired[Status11OrStr]
    reason: NotRequired[Reason2OrStr]
    filings_count: NotRequired[int]
    filings: NotRequired[list[RadarFilingContextDict]]
    cluster_buys_count: NotRequired[int]
    cluster_buys: NotRequired[list[RadarClusterContextDict]]
