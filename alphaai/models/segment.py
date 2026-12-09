from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Segment(SdkBaseModel):
    name: Optional[str] = UNSET
    revenue: Optional[str] = UNSET
    """The segment's figure exactly as the filing printed it. A segment table names its unit in the header far more
    often than in the cell, so use the three companions below to compute."""

    yoy_change: OptionalNullable[str] = UNSET
    qoq_change: OptionalNullable[str] = UNSET
    driver: Optional[str] = UNSET
    numeric: OptionalNullable[float] = UNSET
    """``revenue`` as a number at the face scale it was printed. Null when the field carries no figure."""

    unit: OptionalNullable[str] = UNSET
    """ISO-style currency code, ``pct`` for a percentage, null when the cell prints no currency (or holds a volume, such
    as units delivered)."""

    scale: Optional[Any] = UNSET


class SegmentDict(TypedDict):
    name: NotRequired[str]
    revenue: NotRequired[str]
    yoy_change: NotRequired[str | None]
    qoq_change: NotRequired[str | None]
    driver: NotRequired[str]
    numeric: NotRequired[float | None]
    unit: NotRequired[str | None]
    scale: NotRequired[Any]
