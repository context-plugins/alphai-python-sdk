from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.calendar import Calendar
from .apis.coverage_api import CoverageApi
from .apis.news import News
from .apis.o_auth import OAuth
from .apis.radar import Radar
from .apis.stories import Stories
from .apis.symbols import Symbols
from .apis.well_known import WellKnown
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAlphaaiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AlphaaiClient(BaseAlphaaiClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        api_key: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            api_key=BearerAuthScheme(api_key) if api_key is not None else UnconfiguredAuthScheme("api_key")
        )

    @cached_property
    def well_known(self) -> WellKnown:
        return WellKnown(self._raw_client, self._server)

    @cached_property
    def calendar(self) -> Calendar:
        return Calendar(self._raw_client, self._server, self._auth)

    @cached_property
    def coverage_api(self) -> CoverageApi:
        return CoverageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def news(self) -> News:
        return News(self._raw_client, self._server, self._auth)

    @cached_property
    def o_auth(self) -> OAuth:
        return OAuth(self._raw_client, self._server)

    @cached_property
    def radar(self) -> Radar:
        return Radar(self._raw_client, self._server, self._auth)

    @cached_property
    def stories(self) -> Stories:
        return Stories(self._raw_client, self._server, self._auth)

    @cached_property
    def symbols(self) -> Symbols:
        return Symbols(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AlphaaiClient
