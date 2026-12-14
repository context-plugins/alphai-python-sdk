from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verdict_vs_prior_guidance import VerdictVsPriorGuidanceOrStr


class VsPriorGuidance(SdkBaseModel):
    metric: Optional[str] = UNSET
    prior_guidance: Optional[str] = UNSET
    actual: Optional[str] = UNSET
    verdict: Optional[VerdictVsPriorGuidanceOrStr] = UNSET


class VsPriorGuidanceDict(TypedDict):
    metric: NotRequired[str]
    prior_guidance: NotRequired[str]
    actual: NotRequired[str]
    verdict: NotRequired[VerdictVsPriorGuidanceOrStr]
