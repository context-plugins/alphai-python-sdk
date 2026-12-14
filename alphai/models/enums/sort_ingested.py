from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortIngested(str, Enum):
    PUBLISHED = "published"
    INGESTED = "ingested"

    __str__ = str.__str__


SortIngestedOrStr: TypeAlias = Annotated[SortIngested | str, open_enum_validator(SortIngested)]
