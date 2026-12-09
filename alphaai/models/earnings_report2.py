from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.verdict import VerdictOrStr
from .key_metric import KeyMetric, KeyMetricDict
from .quote import Quote, QuoteDict
from .segment import Segment, SegmentDict
from .vs_prior_guidance1 import VsPriorGuidance1, VsPriorGuidance1Dict


class EarningsReport2(SdkBaseModel):
    """AlphAI's own structured analysis of an earnings release (SEC Form 8-K item 2.02, or Form 6-K for a foreign
    private issuer — half-year and full-year periods, IFRS and non-USD figures copied as reported), written by an LLM.
    Every figure is checked against the filing text before storage (the guided figures in ``vs_prior_guidance`` against
    the company's previous filing). A ``key_metrics`` or ``segments`` row holding a figure the filing does not print, or
    a ``key_metrics`` row whose value, prior period and printed change do not add up, is dropped. If a figure elsewhere
    in the read still cannot be matched after a second attempt, the read is published with
    ``numbers_verified_from_document: false``. A figure in the metrics or the narrative can still be misread. Consensus
    estimates and price targets are omitted because they are not in the filing. MCP ``alphai_article`` returns the
    structured read; connector ``fetch`` includes its metrics, comparisons, segments, guidance and limitations in the
    citation-ready ``text`` when a completed read exists."""

    company: str
    ticker: str
    fiscal_period: str
    period_end: OptionalNullable[str] = UNSET
    headline: str
    verdict: VerdictOrStr
    verdict_reason: Optional[str] = UNSET
    key_metrics: list[KeyMetric]
    segments: Optional[list[Segment]] = UNSET
    guidance: Optional[Any] = UNSET
    vs_prior_guidance: Optional[list[VsPriorGuidance1]] = UNSET
    """The company's own guidance from its previous earnings release, as AlphAI read it, set against the figure this
    release reports for the same metric and period. Filled when the previous outlook covered the period this release
    reports (a quarter, or the full year in a fourth-quarter or annual release); an annual outlook in a quarterly
    release is not compared. ``actual`` is a value of this read's own ``key_metrics`` or ``segments``;
    ``prior_guidance`` was checked against the previous filing when that read was published."""

    capital_returns: Optional[list[str]] = UNSET
    balance_sheet_cash_flow: Optional[list[str]] = UNSET
    drivers: Optional[list[str]] = UNSET
    concerns: Optional[list[str]] = UNSET
    what_to_watch: Optional[list[str]] = UNSET
    quotes: Optional[list[Quote]] = UNSET
    analysis: str
    """Several paragraphs of grounded analysis."""

    missing_items: Optional[list[str]] = UNSET
    """What the filing did NOT state, named rather than guessed. When the company's previous outlook was found but held
    nothing for this period, one item says so."""

    numbers_verified_from_document: Optional[bool] = UNSET
    """False when, after a second attempt, the read still holds a figure or a unit that could not be matched to the
    filing text, or the model itself reported one it could not confirm. Check such a read against the filing. True means
    the read passed the check, which allows one unmatched figure in the narrative of a first attempt; it does not mean
    each figure was read correctly."""

    table_scale: Optional[Any] = UNSET


class EarningsReport2Dict(TypedDict):
    company: str
    ticker: str
    fiscal_period: str
    period_end: NotRequired[str | None]
    headline: str
    verdict: VerdictOrStr
    verdict_reason: NotRequired[str]
    key_metrics: list[KeyMetricDict]
    segments: NotRequired[list[SegmentDict]]
    guidance: NotRequired[Any]
    vs_prior_guidance: NotRequired[list[VsPriorGuidance1Dict]]
    capital_returns: NotRequired[list[str]]
    balance_sheet_cash_flow: NotRequired[list[str]]
    drivers: NotRequired[list[str]]
    concerns: NotRequired[list[str]]
    what_to_watch: NotRequired[list[str]]
    quotes: NotRequired[list[QuoteDict]]
    analysis: str
    missing_items: NotRequired[list[str]]
    numbers_verified_from_document: NotRequired[bool]
    table_scale: NotRequired[Any]
