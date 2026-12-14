from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonRadarTickerContext(str, Enum):
    NON_SEC_SYMBOL = "non_sec_symbol"
    UNKNOWN_SYMBOL = "unknown_symbol"
    MISSING_CIK = "missing_cik"
    ISSUER_CHANGED = "issuer_changed"

    __str__ = str.__str__


ReasonRadarTickerContextOrStr: TypeAlias = Annotated[
    ReasonRadarTickerContext | str, open_enum_validator(ReasonRadarTickerContext)
]
