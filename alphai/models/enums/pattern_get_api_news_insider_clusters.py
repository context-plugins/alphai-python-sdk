from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PatternGetApiNewsInsiderClusters(str, Enum):
    OPEN_MARKET = "open_market"
    PLAN_OR_OFFERING = "plan_or_offering"
    HOLDERS_ONLY = "holders_only"
    ALL = "all"

    __str__ = str.__str__


PatternGetApiNewsInsiderClustersOrStr: TypeAlias = Annotated[
    PatternGetApiNewsInsiderClusters | str, open_enum_validator(PatternGetApiNewsInsiderClusters)
]
