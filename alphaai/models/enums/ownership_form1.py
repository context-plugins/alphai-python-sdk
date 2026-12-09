from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnershipForm1(str, Enum):
    """Direct or indirect holding pool."""

    D = "D"
    I_ = "I"

    __str__ = str.__str__


OwnershipForm1OrStr: TypeAlias = Annotated[OwnershipForm1 | str, open_enum_validator(OwnershipForm1)]
