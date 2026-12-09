from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort2GetRadarSnapshot(str, Enum):
    """score, stories (total), model_stories, sentiment or sentiment_change (current minus prior window). Missing values
    last; ties use total story count then ticker."""

    SCORE = "score"
    STORIES = "stories"
    MODEL_STORIES = "model_stories"
    SENTIMENT = "sentiment"
    SENTIMENT_CHANGE = "sentiment_change"

    __str__ = str.__str__


Sort2GetRadarSnapshotOrStr: TypeAlias = Annotated[
    Sort2GetRadarSnapshot | str, open_enum_validator(Sort2GetRadarSnapshot)
]
