from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerdictVsPriorGuidance(str, Enum):
    ABOVE = "above"
    IN_LINE = "in line"
    BELOW = "below"
    N_A = "n/a"

    __str__ = str.__str__


VerdictVsPriorGuidanceOrStr: TypeAlias = Annotated[
    VerdictVsPriorGuidance | str, open_enum_validator(VerdictVsPriorGuidance)
]
