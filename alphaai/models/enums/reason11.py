from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason11(str, Enum):
    DISABLED = "disabled"
    MISSING = "missing"
    STALE = "stale"
    FUTURE = "future"
    INVALID = "invalid"
    READ_FAILED = "read_failed"

    __str__ = str.__str__


Reason11OrStr: TypeAlias = Annotated[Reason11 | str, open_enum_validator(Reason11)]
