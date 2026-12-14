from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortGetApiNewsInsiderClusters(str, Enum):
    RECENT = "recent"
    BUYERS = "buyers"
    VALUE = "value"

    __str__ = str.__str__


SortGetApiNewsInsiderClustersOrStr: TypeAlias = Annotated[
    SortGetApiNewsInsiderClusters | str, open_enum_validator(SortGetApiNewsInsiderClusters)
]
