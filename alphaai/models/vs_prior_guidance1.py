from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verdict1 import Verdict1OrStr


class VsPriorGuidance1(SdkBaseModel):
    metric: Optional[str] = UNSET
    prior_guidance: Optional[str] = UNSET
    """Guided figure or range"""

    actual: Optional[str] = UNSET
    """The reported figure"""

    verdict: Optional[Verdict1OrStr] = UNSET


class VsPriorGuidance1Dict(TypedDict):
    metric: NotRequired[str]
    prior_guidance: NotRequired[str]
    actual: NotRequired[str]
    verdict: NotRequired[Verdict1OrStr]
