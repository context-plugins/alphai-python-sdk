from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .brief_signal_dto import BriefSignalDto, BriefSignalDtoDict


class BriefEventDto1(SdkBaseModel):
    uid: str
    story_id: str
    """The story this event belongs to, the same key as ``story_id`` on every news row (the feeds, search,
    ``/api/news/{uid}/``, trending and the MCP tools). Open it with ``/api/stories/{story_id}/``. A Form 4 leg stays a
    separate event and names the story it belongs to. Before 1.63.0 the brief used the uid of the story's current root
    article, which did not open a story whose root had changed."""

    title: str
    summary: str
    url: str
    article_url: str
    source_domain: str
    source_type: str
    time_published: RFC3339DateTime
    matched_tickers: list[str]
    category: str
    relevance_score: int
    information_novelty: Optional[int] = UNSET
    actionability: Optional[str] = UNSET
    signals: Optional[list[BriefSignalDto]] = UNSET
    earnings_available: bool = False


class BriefEventDto1Dict(TypedDict):
    uid: str
    story_id: str
    title: str
    summary: str
    url: str
    article_url: str
    source_domain: str
    source_type: str
    time_published: RFC3339DateTime
    matched_tickers: list[str]
    category: str
    relevance_score: int
    information_novelty: NotRequired[int]
    actionability: NotRequired[str]
    signals: NotRequired[list[BriefSignalDtoDict]]
    earnings_available: NotRequired[bool]
