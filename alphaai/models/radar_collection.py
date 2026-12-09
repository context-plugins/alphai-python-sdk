from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status1 import Status1OrStr


class RadarCollection(SdkBaseModel):
    status: Status1OrStr
    reasons: list[str]
    required_channels: list[str]


class RadarCollectionDict(TypedDict):
    status: Status1OrStr
    reasons: list[str]
    required_channels: list[str]
