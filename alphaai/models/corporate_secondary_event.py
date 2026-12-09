from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .corporate_event_fact import CorporateEventFact, CorporateEventFactDict
from .enums.corporate_event_type import CorporateEventTypeOrStr


class CorporateSecondaryEvent(SdkBaseModel):
    """Another event reported in the same document as the main one."""

    type_: CorporateEventTypeOrStr = Field(alias="type")
    facts: list[CorporateEventFact]
    """The facts of this event, quoted from the document."""


class CorporateSecondaryEventDict(TypedDict):
    type_: CorporateEventTypeOrStr
    facts: list[CorporateEventFactDict]
