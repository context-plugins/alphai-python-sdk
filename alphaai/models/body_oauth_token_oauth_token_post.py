from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BodyOauthTokenOauthTokenPost(SdkBaseModel):
    grant_type: Optional[str] = UNSET
    code: Optional[str] = UNSET
    code_verifier: Optional[str] = UNSET
    redirect_uri: Optional[str] = UNSET
    refresh_token: Optional[str] = UNSET
    client_id: Optional[str] = UNSET


class BodyOauthTokenOauthTokenPostDict(TypedDict):
    grant_type: NotRequired[str]
    code: NotRequired[str]
    code_verifier: NotRequired[str]
    redirect_uri: NotRequired[str]
    refresh_token: NotRequired[str]
    client_id: NotRequired[str]
