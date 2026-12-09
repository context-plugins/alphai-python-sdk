from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Decision(str, Enum):
    """Was the sale the insider's own decision? Read from the whole filing, in this order: the 10b5-1 checkbox; a
    footnote that names the mechanism (a plan, a tax sale on vesting, an exercise cover, a sale the insider did not
    control); then, for officers and for directors who are not 10% owners, the filing's own share arithmetic (what was
    sold against what vested or was exercised in the same filing). A sale none of these explains is ``discretionary``.
    ``discretionary``: the insider chose to sell. ``plan_like``: the sale follows from a plan or from paperwork.
    ``unknown``: the filing does not let us tell. An event with several sales is ``discretionary`` if any of them is,
    else ``unknown`` if any of them is, else ``plan_like``. ``null`` when the event holds no sale (purchases, ``D`` and
    other codes are not labelled). The label can be revised when the reading rules improve: the feed always carries the
    current one, ``sort=ingested`` does not send a revised event again, and the single-article lookup
    ``/api/news/{uid}/`` is cached for long, so it can show an older label., The sale label, folded exactly like the
    feed's ``InsiderEvent.decision``. ``null`` for an event without a sale (``transaction_code`` ``P`` or ``D``: a sale
    to the issuer counts as ``sell`` on this page but is not labelled)."""

    DISCRETIONARY = "discretionary"
    PLAN_LIKE = "plan_like"
    UNKNOWN = "unknown"

    __str__ = str.__str__


DecisionOrStr: TypeAlias = Annotated[Decision | str, open_enum_validator(Decision)]
