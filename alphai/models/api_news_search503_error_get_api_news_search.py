from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extra import Extra, ExtraDict


class ApiNewsSearch503ErrorGetApiNewsSearch(SdkBaseModel):
    message: Optional[str] = UNSET
    extra: Optional[Extra] = UNSET


class ApiNewsSearch503ErrorGetApiNewsSearchDict(TypedDict):
    message: NotRequired[str]
    extra: NotRequired[ExtraDict]
