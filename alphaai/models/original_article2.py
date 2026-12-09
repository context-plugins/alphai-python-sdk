from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .topic import Topic, TopicDict


class OriginalArticle2(SdkBaseModel):
    """The article as fetched from the source. ``raw_text`` is intentionally NOT exposed here."""

    id: Optional[int] = UNSET
    uid: str
    title: str
    url: str
    """Where the article can be read: the publisher's own page. For a PR Newswire release (``source_domain``
    ``prnewswire.com``) it is the release's permanent page on alphai.io with the licensed full text. For a Bloomberg row
    (``source_domain`` ``bloomberg.com``) it is the Bloomberg article, readable with a Bloomberg subscription."""

    time_published: RFC3339DateTime
    authors: Optional[list[str]] = UNSET
    """Article authors. On SEC Form 4 rows: every reporting owner of the filing, primary first — a joint filing by a
    holding vehicle and the person behind it lists both."""

    summary: str
    """AI-generated summary safe to redistribute. On a Bloomberg row it is a one-sentence restatement of the headline
    feed item, or the attributed headline itself when no restatement passed our checks."""

    banner_image: OptionalNullable[str] = UNSET
    source: str
    source_domain: Optional[str] = UNSET
    topics: Optional[list[Topic]] = UNSET
    tickers_sentiment: Optional[list[dict[str, Any]]] = UNSET
    ownership_form: Optional[Any] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET
    """When AlphAI received the article — NOT its publish time (that is ``time_published``). Use it to judge how fresh a
    pickup is. Do not build "what's new" polling on this field; that is what ``sort=ingested`` on ``/api/news/`` and
    ``/api/news/insider/`` is for."""

    updated_at: Optional[RFC3339DateTime] = UNSET
    """Last time the stored article row was touched (including internal maintenance). Informational only."""


class OriginalArticle2Dict(TypedDict):
    id: NotRequired[int]
    uid: str
    title: str
    url: str
    time_published: RFC3339DateTime
    authors: NotRequired[list[str]]
    summary: str
    banner_image: NotRequired[str | None]
    source: str
    source_domain: NotRequired[str]
    topics: NotRequired[list[TopicDict]]
    tickers_sentiment: NotRequired[list[dict[str, Any]]]
    ownership_form: NotRequired[Any]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
