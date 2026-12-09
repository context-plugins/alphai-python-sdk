from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side2GetApiSymbolsByTickerInsiderTrades(str, Enum):
    """Filters the paginated ``events`` list only; the first page's aggregates always cover both sides."""

    BUY = "buy"
    SELL = "sell"
    ALL = "all"

    __str__ = str.__str__


Side2GetApiSymbolsByTickerInsiderTradesOrStr: TypeAlias = Annotated[
    Side2GetApiSymbolsByTickerInsiderTrades | str, open_enum_validator(Side2GetApiSymbolsByTickerInsiderTrades)
]
