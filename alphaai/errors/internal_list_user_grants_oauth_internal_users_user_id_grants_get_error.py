from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _InternalListUserGrantsOauthInternalUsersUserIdGrantsGetError:
    def map(self, status_code: int, content: bytes) -> InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


internal_list_user_grants_oauth_internal_users_user_id_grants_get_error_mapper: Final[
    ErrorMapper[InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody]
] = _InternalListUserGrantsOauthInternalUsersUserIdGrantsGetError()
