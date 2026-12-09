from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Pattern2(str, Enum):
    OPEN_MARKET = "open_market"

    __str__ = str.__str__


Pattern2OrStr: TypeAlias = Annotated[Pattern2 | str, open_enum_validator(Pattern2)]
