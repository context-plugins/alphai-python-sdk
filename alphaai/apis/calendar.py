from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_api_calendar_earnings_error import (
    GetApiCalendarEarningsErrorBody,
    get_api_calendar_earnings_error_mapper,
)
from ..errors.get_api_calendar_error import GetApiCalendarErrorBody, get_api_calendar_error_mapper
from ..models.calendar_events import CalendarEvents
from ..models.earnings_calendar import EarningsCalendar
from ..models.enums.country_get_api_calendar import CountryGetApiCalendarOrStr
from ..models.enums.detail_get_api_calendar_earnings import DetailGetApiCalendarEarningsOrStr
from ..models.enums.importance_get_api_calendar import ImportanceGetApiCalendarOrStr
from ..server.server import Server


class Calendar:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalendarWithRawResponse(client, server, auth)

    def get_api_calendar(
        self,
        *,
        from_date: str | None = None,
        to_date: str | None = None,
        event_key: str | None = None,
        importance: ImportanceGetApiCalendarOrStr | None = None,
        country: CountryGetApiCalendarOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalendarEvents:
        """The official forward schedule of US macro releases: FOMC decisions (with SEP and press-conference markers)
        and minutes, CPI, PPI, the jobs report (nonfarm payrolls), GDP estimates (advance/second/third), PCE, advance
        retail sales, weekly jobless claims and JOLTS — sourced from the agencies' own schedule pages (Fed, BLS, BEA,
        Census, DOL).

        Each occurrence carries a stable ``uid`` (``US-CPI-2026-07``) that survives reschedules: a moved release keeps
        its identity, updates ``scheduled_at`` and reports ``schedule_status``. ``phase`` says only whether the
        scheduled moment has passed (``upcoming``/``elapsed``) — it deliberately does not claim the agency actually
        published. Pair the calendar with ``/api/news/macro/`` to read what a release meant once it's out.

        The window is ``[from_date, to_date)`` — from inclusive, to exclusive; date-only values mean UTC midnight;
        defaults are today (UTC) → +7 days; the span is capped at 400 days. No pagination: a full year of every series
        is ~250 rows (hard cap 500), ordered by ``scheduled_at`` ascending. Cancelled and postponed occurrences stay in
        the response with their ``schedule_status``.

        Args:
            from_date: Window start, inclusive. ``YYYY-MM-DD`` (UTC midnight) or an ISO datetime (naive = UTC). Default:
                today, UTC midnight.
            to_date: Window end, exclusive. Same formats. Default ``from_date`` + 7 days; span capped at 400 days.
            event_key: Narrow to specific series, comma-separated. Unknown keys return 400.
            importance: Narrow by importance tier.
            country: v1 covers US releases only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Occurrences within the window, ``scheduled_at`` ascending.

        Raises:
            ApiError: Unknown parameter or value, a malformed date, ``to_date`` not after ``from_date``, or a window
                over 400 days. Missing or invalid API key. Rate limit exceeded — either the per-minute burst cap or the
                per-day volume cap. The ``Retry-After`` header is the earliest second a retry can succeed, not a guess
                (a burst block is short, ≤60s; a day-cap block is capped at 3600s — the true reset is
                ``X-RateLimit-Reset``). The ``X-RateLimit-*`` trio shows the daily volume budget. The body's ``extra``
                names your tier, its ``limit_per_minute`` / ``limit_per_day``, ``retry_after_seconds``, and — below Pro
                — an ``upgrade`` block with the higher tiers' caps and the pricing URL. A rejected request does not
                itself consume quota, so retrying after ``Retry-After`` costs you nothing extra. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_calendar(
                from_date=from_date,
                to_date=to_date,
                event_key=event_key,
                importance=importance,
                country=country,
                request_options=request_options,
            ),
        )

    def get_api_calendar_earnings(
        self,
        *,
        from_date: Date | None = None,
        to_date: Date | None = None,
        ticker: str | None = None,
        sector: str | None = None,
        detail: DetailGetApiCalendarEarningsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EarningsCalendar:
        """Companies with an upcoming report date, by day. Only dates the source marks as confirmed are listed;
        estimates are left out, so later days fill in as companies announce, and a company missing here may still
        report. Covers large and actively followed companies, not every listing.

        Today and the 7 days before it also list the companies whose report we read, on the day the filing landed, with
        ``status`` ``reported``. Set ``from_date`` to reach them; the default window starts today. A company can appear
        on a past day and on a later date when the source still holds that date.

        One row per company on a day, share classes included. Rows are ordered by day, then by how much recent news the
        company drew. There is no pagination: the window and the calendar's own size bound the response.

        ``report_date`` is a New York market day. ``session`` is the expected session when the source states one, never
        an exact time. ``status`` turns to ``reported`` once the company's SEC filing lands, which can be up to two days
        before ``report_date``; ``reported_at`` is then that filing's acceptance time. A company outside SEC filings (a
        foreign local listing) stays ``scheduled``.

        ``detail=full`` adds ``previous_read``: the company's own guidance and what to watch, from our AI read of its
        previous report. It is not an analyst estimate. It also adds ``report_read``, the uid, listing, period and
        verdict of our read of the report the row is about. Use ``/api/symbols/{ticker}/earnings/`` for the reads
        themselves and ``/api/calendar/`` for macro releases.

        Args:
            from_date: First market day, inclusive, ``YYYY-MM-DD``. Default: today in New York. Days more than 7 days
                before today hold no rows.
            to_date: Last market day, exclusive. Default ``from_date`` + 7 days; span capped at 45 days.
            ticker: Only these companies, comma-separated, up to 50. Another share class of a company matches and
                answers under the symbol you asked for.
            sector: Only this sector, case-insensitive, as ``/api/symbols/`` spells it.
            detail: ``full`` adds ``previous_read`` and ``report_read`` to each row.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Companies reporting, or having reported, in the window.

        Raises:
            ApiError: Unknown parameter or value, a malformed date, ``to_date`` not after ``from_date``, a window over
                45 days, or more than 50 tickers. Missing or invalid API key, or the account behind the key is suspended
                for breaking the Terms of Service. A suspended account gets ``extra.code`` = ``account_blocked`` and
                ``extra.reason`` (one of ``multi_account``, ``quota_evasion``, ``abuse``, ``other``); ``message`` names
                the Terms sections and how to appeal. Any other 401 has no ``extra.code``. Rate limit exceeded — either
                the per-minute burst cap or the per-day volume cap. The ``Retry-After`` header is the earliest second a
                retry can succeed, not a guess (a burst block is short, ≤60s; a day-cap block is capped at 3600s — the
                true reset is ``X-RateLimit-Reset``). The ``X-RateLimit-*`` trio shows the daily volume budget. The
                body's ``extra`` names your tier, its ``limit_per_minute`` / ``limit_per_day``, ``retry_after_seconds``,
                and — below Pro — an ``upgrade`` block with the higher tiers' caps and the pricing URL. A rejected
                request does not itself consume quota, so retrying after ``Retry-After`` costs you nothing extra.
                ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_calendar_earnings(
                from_date=from_date,
                to_date=to_date,
                ticker=ticker,
                sector=sector,
                detail=detail,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CalendarWithRawResponse:
        return self._with_raw_response


class AsyncCalendar:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalendarWithRawResponse(client, server, auth)

    async def get_api_calendar(
        self,
        *,
        from_date: str | None = None,
        to_date: str | None = None,
        event_key: str | None = None,
        importance: ImportanceGetApiCalendarOrStr | None = None,
        country: CountryGetApiCalendarOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalendarEvents:
        """The official forward schedule of US macro releases: FOMC decisions (with SEP and press-conference markers)
        and minutes, CPI, PPI, the jobs report (nonfarm payrolls), GDP estimates (advance/second/third), PCE, advance
        retail sales, weekly jobless claims and JOLTS — sourced from the agencies' own schedule pages (Fed, BLS, BEA,
        Census, DOL).

        Each occurrence carries a stable ``uid`` (``US-CPI-2026-07``) that survives reschedules: a moved release keeps
        its identity, updates ``scheduled_at`` and reports ``schedule_status``. ``phase`` says only whether the
        scheduled moment has passed (``upcoming``/``elapsed``) — it deliberately does not claim the agency actually
        published. Pair the calendar with ``/api/news/macro/`` to read what a release meant once it's out.

        The window is ``[from_date, to_date)`` — from inclusive, to exclusive; date-only values mean UTC midnight;
        defaults are today (UTC) → +7 days; the span is capped at 400 days. No pagination: a full year of every series
        is ~250 rows (hard cap 500), ordered by ``scheduled_at`` ascending. Cancelled and postponed occurrences stay in
        the response with their ``schedule_status``.

        Args:
            from_date: Window start, inclusive. ``YYYY-MM-DD`` (UTC midnight) or an ISO datetime (naive = UTC). Default:
                today, UTC midnight.
            to_date: Window end, exclusive. Same formats. Default ``from_date`` + 7 days; span capped at 400 days.
            event_key: Narrow to specific series, comma-separated. Unknown keys return 400.
            importance: Narrow by importance tier.
            country: v1 covers US releases only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Occurrences within the window, ``scheduled_at`` ascending.

        Raises:
            ApiError: Unknown parameter or value, a malformed date, ``to_date`` not after ``from_date``, or a window
                over 400 days. Missing or invalid API key. Rate limit exceeded — either the per-minute burst cap or the
                per-day volume cap. The ``Retry-After`` header is the earliest second a retry can succeed, not a guess
                (a burst block is short, ≤60s; a day-cap block is capped at 3600s — the true reset is
                ``X-RateLimit-Reset``). The ``X-RateLimit-*`` trio shows the daily volume budget. The body's ``extra``
                names your tier, its ``limit_per_minute`` / ``limit_per_day``, ``retry_after_seconds``, and — below Pro
                — an ``upgrade`` block with the higher tiers' caps and the pricing URL. A rejected request does not
                itself consume quota, so retrying after ``Retry-After`` costs you nothing extra. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_calendar(
                from_date=from_date,
                to_date=to_date,
                event_key=event_key,
                importance=importance,
                country=country,
                request_options=request_options,
            ),
        )

    async def get_api_calendar_earnings(
        self,
        *,
        from_date: Date | None = None,
        to_date: Date | None = None,
        ticker: str | None = None,
        sector: str | None = None,
        detail: DetailGetApiCalendarEarningsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EarningsCalendar:
        """Companies with an upcoming report date, by day. Only dates the source marks as confirmed are listed;
        estimates are left out, so later days fill in as companies announce, and a company missing here may still
        report. Covers large and actively followed companies, not every listing.

        Today and the 7 days before it also list the companies whose report we read, on the day the filing landed, with
        ``status`` ``reported``. Set ``from_date`` to reach them; the default window starts today. A company can appear
        on a past day and on a later date when the source still holds that date.

        One row per company on a day, share classes included. Rows are ordered by day, then by how much recent news the
        company drew. There is no pagination: the window and the calendar's own size bound the response.

        ``report_date`` is a New York market day. ``session`` is the expected session when the source states one, never
        an exact time. ``status`` turns to ``reported`` once the company's SEC filing lands, which can be up to two days
        before ``report_date``; ``reported_at`` is then that filing's acceptance time. A company outside SEC filings (a
        foreign local listing) stays ``scheduled``.

        ``detail=full`` adds ``previous_read``: the company's own guidance and what to watch, from our AI read of its
        previous report. It is not an analyst estimate. It also adds ``report_read``, the uid, listing, period and
        verdict of our read of the report the row is about. Use ``/api/symbols/{ticker}/earnings/`` for the reads
        themselves and ``/api/calendar/`` for macro releases.

        Args:
            from_date: First market day, inclusive, ``YYYY-MM-DD``. Default: today in New York. Days more than 7 days
                before today hold no rows.
            to_date: Last market day, exclusive. Default ``from_date`` + 7 days; span capped at 45 days.
            ticker: Only these companies, comma-separated, up to 50. Another share class of a company matches and
                answers under the symbol you asked for.
            sector: Only this sector, case-insensitive, as ``/api/symbols/`` spells it.
            detail: ``full`` adds ``previous_read`` and ``report_read`` to each row.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Companies reporting, or having reported, in the window.

        Raises:
            ApiError: Unknown parameter or value, a malformed date, ``to_date`` not after ``from_date``, a window over
                45 days, or more than 50 tickers. Missing or invalid API key, or the account behind the key is suspended
                for breaking the Terms of Service. A suspended account gets ``extra.code`` = ``account_blocked`` and
                ``extra.reason`` (one of ``multi_account``, ``quota_evasion``, ``abuse``, ``other``); ``message`` names
                the Terms sections and how to appeal. Any other 401 has no ``extra.code``. Rate limit exceeded — either
                the per-minute burst cap or the per-day volume cap. The ``Retry-After`` header is the earliest second a
                retry can succeed, not a guess (a burst block is short, ≤60s; a day-cap block is capped at 3600s — the
                true reset is ``X-RateLimit-Reset``). The ``X-RateLimit-*`` trio shows the daily volume budget. The
                body's ``extra`` names your tier, its ``limit_per_minute`` / ``limit_per_day``, ``retry_after_seconds``,
                and — below Pro — an ``upgrade`` block with the higher tiers' caps and the pricing URL. A rejected
                request does not itself consume quota, so retrying after ``Retry-After`` costs you nothing extra.
                ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_calendar_earnings(
                from_date=from_date,
                to_date=to_date,
                ticker=ticker,
                sector=sector,
                detail=detail,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCalendarWithRawResponse:
        return self._with_raw_response


class CalendarWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_api_calendar(
        self,
        *,
        from_date: str | None = None,
        to_date: str | None = None,
        event_key: str | None = None,
        importance: ImportanceGetApiCalendarOrStr | None = None,
        country: CountryGetApiCalendarOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarEvents, GetApiCalendarErrorBody]:
        """The official forward schedule of US macro releases: FOMC decisions (with SEP and press-conference markers)
        and minutes, CPI, PPI, the jobs report (nonfarm payrolls), GDP estimates (advance/second/third), PCE, advance
        retail sales, weekly jobless claims and JOLTS — sourced from the agencies' own schedule pages (Fed, BLS, BEA,
        Census, DOL).

        Each occurrence carries a stable ``uid`` (``US-CPI-2026-07``) that survives reschedules: a moved release keeps
        its identity, updates ``scheduled_at`` and reports ``schedule_status``. ``phase`` says only whether the
        scheduled moment has passed (``upcoming``/``elapsed``) — it deliberately does not claim the agency actually
        published. Pair the calendar with ``/api/news/macro/`` to read what a release meant once it's out.

        The window is ``[from_date, to_date)`` — from inclusive, to exclusive; date-only values mean UTC midnight;
        defaults are today (UTC) → +7 days; the span is capped at 400 days. No pagination: a full year of every series
        is ~250 rows (hard cap 500), ordered by ``scheduled_at`` ascending. Cancelled and postponed occurrences stay in
        the response with their ``schedule_status``.

        Args:
            from_date: Window start, inclusive. ``YYYY-MM-DD`` (UTC midnight) or an ISO datetime (naive = UTC). Default:
                today, UTC midnight.
            to_date: Window end, exclusive. Same formats. Default ``from_date`` + 7 days; span capped at 400 days.
            event_key: Narrow to specific series, comma-separated. Unknown keys return 400.
            importance: Narrow by importance tier.
            country: v1 covers US releases only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/"),
            query_params=[
                param[str | None]("from_date", from_date),
                param[str | None]("to_date", to_date),
                param[str | None]("event_key", event_key),
                param[ImportanceGetApiCalendarOrStr | None]("importance", importance),
                param[CountryGetApiCalendarOrStr | None]("country", country),
            ],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[CalendarEvents],
            error_mapper=get_api_calendar_error_mapper,
            request_options=request_options,
        )

    def get_api_calendar_earnings(
        self,
        *,
        from_date: Date | None = None,
        to_date: Date | None = None,
        ticker: str | None = None,
        sector: str | None = None,
        detail: DetailGetApiCalendarEarningsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EarningsCalendar, GetApiCalendarEarningsErrorBody]:
        """Companies with an upcoming report date, by day. Only dates the source marks as confirmed are listed;
        estimates are left out, so later days fill in as companies announce, and a company missing here may still
        report. Covers large and actively followed companies, not every listing.

        Today and the 7 days before it also list the companies whose report we read, on the day the filing landed, with
        ``status`` ``reported``. Set ``from_date`` to reach them; the default window starts today. A company can appear
        on a past day and on a later date when the source still holds that date.

        One row per company on a day, share classes included. Rows are ordered by day, then by how much recent news the
        company drew. There is no pagination: the window and the calendar's own size bound the response.

        ``report_date`` is a New York market day. ``session`` is the expected session when the source states one, never
        an exact time. ``status`` turns to ``reported`` once the company's SEC filing lands, which can be up to two days
        before ``report_date``; ``reported_at`` is then that filing's acceptance time. A company outside SEC filings (a
        foreign local listing) stays ``scheduled``.

        ``detail=full`` adds ``previous_read``: the company's own guidance and what to watch, from our AI read of its
        previous report. It is not an analyst estimate. It also adds ``report_read``, the uid, listing, period and
        verdict of our read of the report the row is about. Use ``/api/symbols/{ticker}/earnings/`` for the reads
        themselves and ``/api/calendar/`` for macro releases.

        Args:
            from_date: First market day, inclusive, ``YYYY-MM-DD``. Default: today in New York. Days more than 7 days
                before today hold no rows.
            to_date: Last market day, exclusive. Default ``from_date`` + 7 days; span capped at 45 days.
            ticker: Only these companies, comma-separated, up to 50. Another share class of a company matches and
                answers under the symbol you asked for.
            sector: Only this sector, case-insensitive, as ``/api/symbols/`` spells it.
            detail: ``full`` adds ``previous_read`` and ``report_read`` to each row.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/earnings/"),
            query_params=[
                param[Date | None]("from_date", from_date),
                param[Date | None]("to_date", to_date),
                param[str | None]("ticker", ticker),
                param[str | None]("sector", sector),
                param[DetailGetApiCalendarEarningsOrStr | None]("detail", detail),
            ],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EarningsCalendar],
            error_mapper=get_api_calendar_earnings_error_mapper,
            request_options=request_options,
        )


class AsyncCalendarWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_api_calendar(
        self,
        *,
        from_date: str | None = None,
        to_date: str | None = None,
        event_key: str | None = None,
        importance: ImportanceGetApiCalendarOrStr | None = None,
        country: CountryGetApiCalendarOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarEvents, GetApiCalendarErrorBody]:
        """The official forward schedule of US macro releases: FOMC decisions (with SEP and press-conference markers)
        and minutes, CPI, PPI, the jobs report (nonfarm payrolls), GDP estimates (advance/second/third), PCE, advance
        retail sales, weekly jobless claims and JOLTS — sourced from the agencies' own schedule pages (Fed, BLS, BEA,
        Census, DOL).

        Each occurrence carries a stable ``uid`` (``US-CPI-2026-07``) that survives reschedules: a moved release keeps
        its identity, updates ``scheduled_at`` and reports ``schedule_status``. ``phase`` says only whether the
        scheduled moment has passed (``upcoming``/``elapsed``) — it deliberately does not claim the agency actually
        published. Pair the calendar with ``/api/news/macro/`` to read what a release meant once it's out.

        The window is ``[from_date, to_date)`` — from inclusive, to exclusive; date-only values mean UTC midnight;
        defaults are today (UTC) → +7 days; the span is capped at 400 days. No pagination: a full year of every series
        is ~250 rows (hard cap 500), ordered by ``scheduled_at`` ascending. Cancelled and postponed occurrences stay in
        the response with their ``schedule_status``.

        Args:
            from_date: Window start, inclusive. ``YYYY-MM-DD`` (UTC midnight) or an ISO datetime (naive = UTC). Default:
                today, UTC midnight.
            to_date: Window end, exclusive. Same formats. Default ``from_date`` + 7 days; span capped at 400 days.
            event_key: Narrow to specific series, comma-separated. Unknown keys return 400.
            importance: Narrow by importance tier.
            country: v1 covers US releases only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/"),
            query_params=[
                param[str | None]("from_date", from_date),
                param[str | None]("to_date", to_date),
                param[str | None]("event_key", event_key),
                param[ImportanceGetApiCalendarOrStr | None]("importance", importance),
                param[CountryGetApiCalendarOrStr | None]("country", country),
            ],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[CalendarEvents],
            error_mapper=get_api_calendar_error_mapper,
            request_options=request_options,
        )

    async def get_api_calendar_earnings(
        self,
        *,
        from_date: Date | None = None,
        to_date: Date | None = None,
        ticker: str | None = None,
        sector: str | None = None,
        detail: DetailGetApiCalendarEarningsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EarningsCalendar, GetApiCalendarEarningsErrorBody]:
        """Companies with an upcoming report date, by day. Only dates the source marks as confirmed are listed;
        estimates are left out, so later days fill in as companies announce, and a company missing here may still
        report. Covers large and actively followed companies, not every listing.

        Today and the 7 days before it also list the companies whose report we read, on the day the filing landed, with
        ``status`` ``reported``. Set ``from_date`` to reach them; the default window starts today. A company can appear
        on a past day and on a later date when the source still holds that date.

        One row per company on a day, share classes included. Rows are ordered by day, then by how much recent news the
        company drew. There is no pagination: the window and the calendar's own size bound the response.

        ``report_date`` is a New York market day. ``session`` is the expected session when the source states one, never
        an exact time. ``status`` turns to ``reported`` once the company's SEC filing lands, which can be up to two days
        before ``report_date``; ``reported_at`` is then that filing's acceptance time. A company outside SEC filings (a
        foreign local listing) stays ``scheduled``.

        ``detail=full`` adds ``previous_read``: the company's own guidance and what to watch, from our AI read of its
        previous report. It is not an analyst estimate. It also adds ``report_read``, the uid, listing, period and
        verdict of our read of the report the row is about. Use ``/api/symbols/{ticker}/earnings/`` for the reads
        themselves and ``/api/calendar/`` for macro releases.

        Args:
            from_date: First market day, inclusive, ``YYYY-MM-DD``. Default: today in New York. Days more than 7 days
                before today hold no rows.
            to_date: Last market day, exclusive. Default ``from_date`` + 7 days; span capped at 45 days.
            ticker: Only these companies, comma-separated, up to 50. Another share class of a company matches and
                answers under the symbol you asked for.
            sector: Only this sector, case-insensitive, as ``/api/symbols/`` spells it.
            detail: ``full`` adds ``previous_read`` and ``report_read`` to each row.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/earnings/"),
            query_params=[
                param[Date | None]("from_date", from_date),
                param[Date | None]("to_date", to_date),
                param[str | None]("ticker", ticker),
                param[str | None]("sector", sector),
                param[DetailGetApiCalendarEarningsOrStr | None]("detail", detail),
            ],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EarningsCalendar],
            error_mapper=get_api_calendar_earnings_error_mapper,
            request_options=request_options,
        )
