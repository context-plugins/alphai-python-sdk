from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .all_time import AllTime, AllTimeDict
from .insider_trades_top_insider import InsiderTradesTopInsider, InsiderTradesTopInsiderDict
from .last3_m import Last3M, Last3MDict
from .last12_m import Last12M, Last12MDict


class InsiderTradesSummary(SdkBaseModel):
    last_3m: Last3M
    last_12m: Last12M
    all_time: AllTime
    top_insiders: list[InsiderTradesTopInsider]
    """Most active reporters of the last 12 months, at most five."""


class InsiderTradesSummaryDict(TypedDict):
    last_3m: Last3MDict
    last_12m: Last12MDict
    all_time: AllTimeDict
    top_insiders: list[InsiderTradesTopInsiderDict]
