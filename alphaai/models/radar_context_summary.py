from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.identity_scope import IdentityScopeOrStr
from .enums.max_age_seconds import MaxAgeSecondsOrInt
from .enums.reason11 import Reason11OrStr
from .enums.status2 import Status2OrStr


class RadarContextSummary(SdkBaseModel):
    """Context availability and timing for the selected snapshot, without ticker data."""

    status: Optional[Status2OrStr] = UNSET
    reason: Optional[Reason11OrStr] = UNSET
    as_of: Optional[RFC3339DateTime] = UNSET
    generated_at: Optional[RFC3339DateTime] = UNSET
    age_seconds: Optional[int] = UNSET
    max_age_seconds: Optional[MaxAgeSecondsOrInt] = UNSET
    filings_lookback_days: Optional[int] = UNSET
    cluster_lookback_days: Optional[int] = UNSET
    identity_scope: Optional[IdentityScopeOrStr] = UNSET
    point_in_time: bool = False


class RadarContextSummaryDict(TypedDict):
    status: NotRequired[Status2OrStr]
    reason: NotRequired[Reason11OrStr]
    as_of: NotRequired[RFC3339DateTime]
    generated_at: NotRequired[RFC3339DateTime]
    age_seconds: NotRequired[int]
    max_age_seconds: NotRequired[MaxAgeSecondsOrInt]
    filings_lookback_days: NotRequired[int]
    cluster_lookback_days: NotRequired[int]
    identity_scope: NotRequired[IdentityScopeOrStr]
    point_in_time: NotRequired[bool]
