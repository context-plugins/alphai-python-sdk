from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """``reported`` once the company's SEC filing has landed."""

    SCHEDULED = "scheduled"
    REPORTED = "reported"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
