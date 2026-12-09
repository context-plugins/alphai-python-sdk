from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status3 import Status3OrStr


class StoryLookup(SdkBaseModel):
    """What a story id resolves to. Exactly one of ``story``, ``redirect_to`` and ``article`` is filled, according to
    ``status``."""

    status: Status3OrStr
    story: Optional[Any] = UNSET
    redirect_to: OptionalNullable[str] = UNSET
    """The surviving story's id, when ``status`` is ``merged``."""

    article: Optional[Any] = UNSET


class StoryLookupDict(TypedDict):
    status: Status3OrStr
    story: NotRequired[Any]
    redirect_to: NotRequired[str | None]
    article: NotRequired[Any]
