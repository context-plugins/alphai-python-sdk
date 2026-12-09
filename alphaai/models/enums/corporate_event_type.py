from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CorporateEventType(str, Enum):
    """What a document is about, first of all. One type per row; other events the same document reports are in
    ``event.also``. ``earnings`` — a results release (its numbers are in the ``earnings`` block of the article, not
    here); ``earnings_date`` — the date of an upcoming report or call; ``guidance_update`` — an outlook raised, lowered,
    reaffirmed, withdrawn or initiated; ``exec_change`` — an officer or director appointed or leaving; ``m_and_a`` — an
    acquisition, merger or divestiture; ``offering`` — a sale of shares, units, warrants or convertible notes
    (dilution); ``debt_financing`` — a loan, credit facility or non-convertible notes; ``dividend``; ``buyback``;
    ``contract_award`` — a customer contract, order, licence or supply agreement; ``stock_split`` (forward or reverse);
    ``listing_notice`` — an exchange deficiency notice, regained compliance, delisting or transfer; ``shareholder_vote``
    — results of a shareholder meeting; ``bankruptcy``; ``restructuring`` — layoffs or an exit plan with charges;
    ``clinical_regulatory`` — trial data or a regulator's decision on a product; ``other`` — none of the above."""

    EARNINGS = "earnings"
    EARNINGS_DATE = "earnings_date"
    EXEC_CHANGE = "exec_change"
    M_AND_A = "m_and_a"
    OFFERING = "offering"
    DEBT_FINANCING = "debt_financing"
    DIVIDEND = "dividend"
    BUYBACK = "buyback"
    CONTRACT_AWARD = "contract_award"
    GUIDANCE_UPDATE = "guidance_update"
    STOCK_SPLIT = "stock_split"
    LISTING_NOTICE = "listing_notice"
    SHAREHOLDER_VOTE = "shareholder_vote"
    BANKRUPTCY = "bankruptcy"
    RESTRUCTURING = "restructuring"
    CLINICAL_REGULATORY = "clinical_regulatory"
    OTHER = "other"

    __str__ = str.__str__


CorporateEventTypeOrStr: TypeAlias = Annotated[CorporateEventType | str, open_enum_validator(CorporateEventType)]
