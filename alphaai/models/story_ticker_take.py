from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sentiment import SentimentOrStr


class StoryTickerTake(SdkBaseModel):
    ticker: str
    impact: SentimentOrStr
    note: str
    """One line on why."""


class StoryTickerTakeDict(TypedDict):
    ticker: str
    impact: SentimentOrStr
    note: str
