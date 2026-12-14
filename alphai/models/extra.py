from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_extra import ReasonExtraOrStr


class Extra(SdkBaseModel):
    reason: Optional[ReasonExtraOrStr] = UNSET


class ExtraDict(TypedDict):
    reason: NotRequired[ReasonExtraOrStr]
