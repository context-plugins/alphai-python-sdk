from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Session(str, Enum):
    """Expected session when the source states one, never an exact time."""

    BEFORE_OPEN = "before_open"
    AFTER_CLOSE = "after_close"

    __str__ = str.__str__


SessionOrStr: TypeAlias = Annotated[Session | str, open_enum_validator(Session)]
