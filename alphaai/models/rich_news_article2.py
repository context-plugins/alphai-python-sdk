from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enriched_article import EnrichedArticle, EnrichedArticleDict
from .original_rich_news_article2 import OriginalRichNewsArticle2, OriginalRichNewsArticle2Dict


class RichNewsArticle2(SdkBaseModel):
    original: OriginalRichNewsArticle2
    enrichment: EnrichedArticle
    search_match: Optional[Any] = UNSET
    earnings: Optional[Any] = UNSET
    story_id: OptionalNullable[str] = UNSET
    """The story this article belongs to: a permanent key, the same value for a given story on every surface
    (``/api/news/``, search, trending, the MCP tools and ``/api/stories/``) and across calls. Filled on every row of
    ``/api/news/`` and ``/api/news/search/`` since 1.49.0, and always on ``/api/news/trending/``; a lone article is a
    story of one and names itself. The value is the ``uid`` of the story's first root article and does not change when a
    stronger copy later takes the root over or two stories merge (before 1.49.0 it followed the live root and could move
    once). Resolve it with ``/api/stories/{story_id}/``: ``found`` is a story summarised from two or more publishers,
    ``not_a_story`` means one publisher carried the event (``/api/news/{uid}/`` has the article), ``merged`` names the
    surviving story. ``/api/news/{uid}/`` carries it too; null only on ``/api/news/{uid}/related/``. The
    ``sources_count`` / ``sources`` pair stays collapse-only."""

    sources_count: OptionalNullable[int] = UNSET
    """Story-collapsed responses only. Number of distinct outlets (source domains) covering this story; the same outlet
    running it more than once counts once. Most stories are carried by a single outlet, so this is usually 1. Treat a
    value above 1 as the signal, not the number itself. May exceed the length of ``sources``, which is capped at 10.
    ``null`` in the default feed."""

    sources: OptionalNullable[list[str]] = UNSET
    """Story-collapsed responses only. Distinct source domains covering this story, in first-appearance order, capped at
    10. ``null`` in the default feed."""

    insider: Optional[Any] = UNSET
    filing: Optional[Any] = UNSET
    event: Optional[Any] = UNSET


class RichNewsArticle2Dict(TypedDict):
    original: OriginalRichNewsArticle2Dict
    enrichment: EnrichedArticleDict
    search_match: NotRequired[Any]
    earnings: NotRequired[Any]
    story_id: NotRequired[str | None]
    sources_count: NotRequired[int | None]
    sources: NotRequired[list[str] | None]
    insider: NotRequired[Any]
    filing: NotRequired[Any]
    event: NotRequired[Any]
