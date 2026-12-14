from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonExtra(str, Enum):
    SEARCH_UNAVAILABLE = "search_unavailable"

    __str__ = str.__str__


ReasonExtraOrStr: TypeAlias = Annotated[ReasonExtra | str, open_enum_validator(ReasonExtra)]
