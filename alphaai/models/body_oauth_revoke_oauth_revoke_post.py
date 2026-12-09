from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BodyOauthRevokeOauthRevokePost(SdkBaseModel):
    token: str
    client_id: Optional[str] = UNSET


class BodyOauthRevokeOauthRevokePostDict(TypedDict):
    token: str
    client_id: NotRequired[str]
