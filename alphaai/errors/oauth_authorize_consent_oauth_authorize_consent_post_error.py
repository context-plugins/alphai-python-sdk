from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _OauthAuthorizeConsentOauthAuthorizeConsentPostError:
    def map(self, status_code: int, content: bytes) -> OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


oauth_authorize_consent_oauth_authorize_consent_post_error_mapper: Final[
    ErrorMapper[OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody]
] = _OauthAuthorizeConsentOauthAuthorizeConsentPostError()
