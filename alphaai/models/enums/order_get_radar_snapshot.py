from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderGetRadarSnapshot(str, Enum):
    """asc or desc (default). Missing metrics always remain last."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


OrderGetRadarSnapshotOrStr: TypeAlias = Annotated[
    OrderGetRadarSnapshot | str, open_enum_validator(OrderGetRadarSnapshot)
]
