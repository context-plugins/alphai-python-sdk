from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WindowGetRadarSnapshot(str, Enum):
    """Window ending at as_of, not at wall-clock now."""

    _4H = "4h"
    _24H = "24h"

    __str__ = str.__str__


WindowGetRadarSnapshotOrStr: TypeAlias = Annotated[
    WindowGetRadarSnapshot | str, open_enum_validator(WindowGetRadarSnapshot)
]
