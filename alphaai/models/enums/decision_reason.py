from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DecisionReason(str, Enum):
    """Why the event got its ``decision``, taken from the largest sale that set it. With ``plan_like``: ``plan_10b5_1``
    (the 10b5-1 checkbox, or a footnote that places the sale under a pre-arranged plan, so it can appear with
    ``is_10b5_1: false``), ``tax_withholding`` (shares sold to pay the tax on vesting), ``exercise_cover`` (the sale
    covers the cost of an option exercise and its tax), ``stated_non_discretionary`` (a footnote says the sale was
    automatic or outside the insider's discretion). With ``discretionary``: ``open_market`` (no plan or paperwork
    explains the sale: nothing in the filing points to one, or the sale is far larger than what vested or was
    exercised), ``exercise_and_sell`` (options exercised and the exercised shares sold, beyond what covering the
    exercise needs), ``sold_all_vested`` (the shares sold plus those withheld for tax cover everything that vested).
    With ``unknown``: ``partial_vest_sale`` (part of the newly vested shares sold, more than the tax alone would need,
    or on top of tax already withheld), ``cover_ambiguous`` (the sale could be an exercise cover at a high tax rate or a
    choice), ``mixed_acquisitions`` (the filing both vests shares and exercises options, so the sale cannot be tied to
    either), ``price_disputed`` (the filed price failed our price check, so the arithmetic is not trusted), ``no_lines``
    (we do not hold the rest of the filing). ``null`` when ``decision`` is ``null``, and for an ``unknown`` sale with no
    reason recorded., Why the event got its ``decision``; the same values and meanings as the feed's
    ``InsiderEvent.decision_reason``."""

    PLAN_10B5_1 = "plan_10b5_1"
    TAX_WITHHOLDING = "tax_withholding"
    EXERCISE_COVER = "exercise_cover"
    STATED_NON_DISCRETIONARY = "stated_non_discretionary"
    OPEN_MARKET = "open_market"
    EXERCISE_AND_SELL = "exercise_and_sell"
    SOLD_ALL_VESTED = "sold_all_vested"
    PARTIAL_VEST_SALE = "partial_vest_sale"
    COVER_AMBIGUOUS = "cover_ambiguous"
    MIXED_ACQUISITIONS = "mixed_acquisitions"
    PRICE_DISPUTED = "price_disputed"
    NO_LINES = "no_lines"

    __str__ = str.__str__


DecisionReasonOrStr: TypeAlias = Annotated[DecisionReason | str, open_enum_validator(DecisionReason)]
