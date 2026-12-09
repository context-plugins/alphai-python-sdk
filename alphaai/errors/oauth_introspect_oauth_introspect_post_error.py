from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

OauthIntrospectOauthIntrospectPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _OauthIntrospectOauthIntrospectPostError:
    def map(self, status_code: int, content: bytes) -> OauthIntrospectOauthIntrospectPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


oauth_introspect_oauth_introspect_post_error_mapper: Final[
    ErrorMapper[OauthIntrospectOauthIntrospectPostErrorBody]
] = _OauthIntrospectOauthIntrospectPostError()
