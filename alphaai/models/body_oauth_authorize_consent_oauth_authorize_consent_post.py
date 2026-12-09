from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BodyOauthAuthorizeConsentOauthAuthorizeConsentPost(SdkBaseModel):
    intent: str
    csrf: str
    decision: str


class BodyOauthAuthorizeConsentOauthAuthorizeConsentPostDict(TypedDict):
    intent: str
    csrf: str
    decision: str
