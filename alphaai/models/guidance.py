from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Guidance(SdkBaseModel):
    """Revenue guidance the company gave in that report, as printed. Not an analyst estimate."""

    period: OptionalNullable[str] = UNSET
    revenue: str


class GuidanceDict(TypedDict):
    period: NotRequired[str | None]
    revenue: str
