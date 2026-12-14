from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideGetApiSymbolsByTickerInsiderTrades(str, Enum):
    BUY = "buy"
    SELL = "sell"
    ALL = "all"

    __str__ = str.__str__


SideGetApiSymbolsByTickerInsiderTradesOrStr: TypeAlias = Annotated[
    SideGetApiSymbolsByTickerInsiderTrades | str, open_enum_validator(SideGetApiSymbolsByTickerInsiderTrades)
]
