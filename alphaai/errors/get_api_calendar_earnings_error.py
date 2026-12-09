from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetApiCalendarEarningsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetApiCalendarEarningsError:
    def map(self, status_code: int, content: bytes) -> GetApiCalendarEarningsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_api_calendar_earnings_error_mapper: Final[
    ErrorMapper[GetApiCalendarEarningsErrorBody]
] = _GetApiCalendarEarningsError()
