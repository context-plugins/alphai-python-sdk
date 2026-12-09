from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .corporate_event_fact import CorporateEventFact, CorporateEventFactDict
from .corporate_secondary_event import CorporateSecondaryEvent, CorporateSecondaryEventDict
from .enums.corporate_event_type import CorporateEventTypeOrStr


class CorporateEvent(SdkBaseModel):
    """The corporate event an SEC 8-K, a 6-K earnings release or a PR Newswire release reports: a type, who the issuer
    is in it, and facts quoted from the document. Every quoted value is searched for in the document's text before it is
    published; a value that is not found there is withheld, and ``verified`` says whether that happened. A type settled
    by the 8-K item alone (``shareholder_vote`` for item 5.07, ``bankruptcy`` for 1.03, ``restructuring`` for 2.05,
    ``listing_notice`` for 3.01) has no facts. AI-generated from the document; check the filing before acting on a
    number."""

    type_: CorporateEventTypeOrStr = Field(alias="type")
    stage: OptionalNullable[str] = UNSET
    """How far the event has gone, for ``m_and_a`` (``announced``, ``definitive``, ``completed``, ``terminated``) and
    ``offering`` (``proposed``, ``priced``, ``closed``, ``terminated``). A copy of the ``stage`` fact; ``null`` for the
    other types or when the document does not say."""

    role: Optional[Any] = UNSET
    counterparty: OptionalNullable[str] = UNSET
    """The other party, as named in the document: the target when ``role`` is ``acquirer``, the buyer when it is
    ``target`` or ``seller``, the customer or supplier of a contract. A copy of the ``counterparty`` fact; ``null`` when
    there is none or the name was not found in the text."""

    facts: list[CorporateEventFact]
    """The facts of the event, each quoted from the document. Which names can appear depends on ``type`` (see
    ``CorporateEventFact.name``). May be empty: the type is published even when no fact could be quoted."""

    verified: bool
    """``true`` when nothing was withheld: every quoted fact was found in the document and every enumerated one is a
    known value. ``false`` when at least one fact was dropped by that check, or while the facts are still being read
    (the row then carries the type and an empty ``facts``). The facts that ARE present have all passed the check either
    way."""

    also: list[CorporateSecondaryEvent]
    """Other events the same document reports, each with its own type and facts — typically a dividend, a buyback or a
    guidance change inside an earnings release. ``event_type=`` matches these too. Empty when the document reports one
    event. Since 2026-11-16 an entry may repeat ``type`` for one more PART of the same event: each further note or loan
    tranche (``debt_financing``), offering (``offering``) or executive (``exec_change``) of the document is its own
    entry with its own facts, the first part being the event itself."""


class CorporateEventDict(TypedDict):
    type_: CorporateEventTypeOrStr
    stage: NotRequired[str | None]
    role: NotRequired[Any]
    counterparty: NotRequired[str | None]
    facts: list[CorporateEventFactDict]
    verified: bool
    also: list[CorporateSecondaryEventDict]
