from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Pattern1GetApiNewsInsiderClusters(str, Enum):
    """``open_market`` (default), ``plan_or_offering``, ``holders_only``, or ``all``. Insiders taking a $70M IPO
    allocation is an event too; it is labeled, not hidden, when you ask for it."""

    OPEN_MARKET = "open_market"
    PLAN_OR_OFFERING = "plan_or_offering"
    HOLDERS_ONLY = "holders_only"
    ALL = "all"

    __str__ = str.__str__


Pattern1GetApiNewsInsiderClustersOrStr: TypeAlias = Annotated[
    Pattern1GetApiNewsInsiderClusters | str, open_enum_validator(Pattern1GetApiNewsInsiderClusters)
]
