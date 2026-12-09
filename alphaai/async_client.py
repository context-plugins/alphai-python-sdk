from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.calendar import AsyncCalendar
from .apis.coverage_api import AsyncCoverageApi
from .apis.news import AsyncNews
from .apis.o_auth import AsyncOAuth
from .apis.radar import AsyncRadar
from .apis.stories import AsyncStories
from .apis.symbols import AsyncSymbols
from .apis.well_known import AsyncWellKnown
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAlphaaiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAlphaaiClient(BaseAlphaaiClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        api_key: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AlphaaiClient/1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if api_key is None:
            api_key = os.environ.get("ALPHAAI_API_KEY", "").strip() or None
        self._auth = AsyncAuthSchemes(
            api_key=AsyncBearerAuthScheme(api_key) if api_key is not None else UnconfiguredAuthScheme("api_key")
        )

    @cached_property
    def well_known(self) -> AsyncWellKnown:
        return AsyncWellKnown(self._raw_client, self._server)

    @cached_property
    def calendar(self) -> AsyncCalendar:
        return AsyncCalendar(self._raw_client, self._server, self._auth)

    @cached_property
    def coverage_api(self) -> AsyncCoverageApi:
        return AsyncCoverageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def news(self) -> AsyncNews:
        return AsyncNews(self._raw_client, self._server, self._auth)

    @cached_property
    def o_auth(self) -> AsyncOAuth:
        return AsyncOAuth(self._raw_client, self._server)

    @cached_property
    def radar(self) -> AsyncRadar:
        return AsyncRadar(self._raw_client, self._server, self._auth)

    @cached_property
    def stories(self) -> AsyncStories:
        return AsyncStories(self._raw_client, self._server, self._auth)

    @cached_property
    def symbols(self) -> AsyncSymbols:
        return AsyncSymbols(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAlphaaiClient
