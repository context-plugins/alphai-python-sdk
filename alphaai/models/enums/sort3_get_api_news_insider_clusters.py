from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort3GetApiNewsInsiderClusters(str, Enum):
    """``recent`` (default) — newest ``known_at`` first; ``buyers`` — most independent buyers first, ties by value;
    ``value`` — largest ``total_usd`` first, unknown totals last. Cursors are sort-specific."""

    RECENT = "recent"
    BUYERS = "buyers"
    VALUE = "value"

    __str__ = str.__str__


Sort3GetApiNewsInsiderClustersOrStr: TypeAlias = Annotated[
    Sort3GetApiNewsInsiderClusters | str, open_enum_validator(Sort3GetApiNewsInsiderClusters)
]
