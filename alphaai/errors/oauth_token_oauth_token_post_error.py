from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

OauthTokenOauthTokenPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _OauthTokenOauthTokenPostError:
    def map(self, status_code: int, content: bytes) -> OauthTokenOauthTokenPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


oauth_token_oauth_token_post_error_mapper: Final[
    ErrorMapper[OauthTokenOauthTokenPostErrorBody]
] = _OauthTokenOauthTokenPostError()
