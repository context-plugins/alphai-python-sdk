<!-- Generated file — do not edit; regenerated with the SDK. -->

# Calendar — operations

Accessor: `client.calendar` · Source: `alphaai/apis/calendar.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calendar.get_api_calendar

- **Route**: `GET /api/calendar/`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_api_calendar(*, from_date: str | None = None, to_date: str | None = None, event_key: str | None = None, importance: ImportanceGetApiCalendarOrStr | None = None, country: CountryGetApiCalendarOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_date` — query · `to_date` — query · `event_key` — query · `importance` — query · `country` — query
- **Returns (parsed)**: `CalendarEvents`
- **Returns (raw)**: `ApiResult[CalendarEvents, GetApiCalendarErrorBody]`
- **Error**: `GetApiCalendarErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ImportanceGetApiCalendarOrStr` | `alphaai/models/enums/importance_get_api_calendar.py` |
| `CountryGetApiCalendarOrStr` | `alphaai/models/enums/country_get_api_calendar.py` |
| `CalendarEvents` | `alphaai/models/calendar_events.py` |
| `GetApiCalendarErrorBody` | `alphaai/errors/get_api_calendar_error.py` |
| `Error` | `alphaai/models/error.py` |

### client.calendar.get_api_calendar_earnings

- **Route**: `GET /api/calendar/earnings/`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_api_calendar_earnings(*, from_date: Date | None = None, to_date: Date | None = None, ticker: str | None = None, sector: str | None = None, detail: DetailGetApiCalendarEarningsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_date` — query · `to_date` — query · `ticker` — query · `sector` — query · `detail` — query
- **Returns (parsed)**: `EarningsCalendar`
- **Returns (raw)**: `ApiResult[EarningsCalendar, GetApiCalendarEarningsErrorBody]`
- **Error**: `GetApiCalendarEarningsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailGetApiCalendarEarningsOrStr` | `alphaai/models/enums/detail_get_api_calendar_earnings.py` |
| `EarningsCalendar` | `alphaai/models/earnings_calendar.py` |
| `GetApiCalendarEarningsErrorBody` | `alphaai/errors/get_api_calendar_earnings_error.py` |
| `Error` | `alphaai/models/error.py` |

