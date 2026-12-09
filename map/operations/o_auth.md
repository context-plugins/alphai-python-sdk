<!-- Generated file — do not edit; regenerated with the SDK. -->

# OAuth — operations

Accessor: `client.o_auth` · Source: `alphaai/apis/o_auth.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.o_auth.internal_list_user_grants_oauth_internal_users_user_id_grants_get

- **Route**: `GET /oauth/internal/users/{user_id}/grants`
- **Server**: `secondary`
- **Signature**: `def internal_list_user_grants_oauth_internal_users_user_id_grants_get(user_id: int, *, x_internal_ts: str | None = None, x_internal_sig: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — path · `x_internal_ts` — header `X-Internal-Ts` · `x_internal_sig` — header `X-Internal-Sig`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody]`
- **Error**: `InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody` | `alphaai/errors/internal_list_user_grants_oauth_internal_users_user_id_grants_get_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete

- **Route**: `DELETE /oauth/internal/users/{user_id}/grants/{client_id}`
- **Server**: `secondary`
- **Signature**: `def internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(user_id: int, client_id: str, *, x_internal_ts: str | None = None, x_internal_sig: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `client_id`
- **Params**: `user_id` — path · `client_id` — path · `x_internal_ts` — header `X-Internal-Ts` · `x_internal_sig` — header `X-Internal-Sig`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody]`
- **Error**: `InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody` | `alphaai/errors/internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.oauth_authorize_consent_oauth_authorize_consent_post

- **Route**: `POST /oauth/authorize/consent`
- **Server**: `secondary`
- **Signature**: `def oauth_authorize_consent_oauth_authorize_consent_post(content_type: ContentTypeOrStr, intent: str, csrf: str, decision: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`, `intent`, `csrf`, `decision`
- **Params**: `content_type` — header `Content-Type` · `intent` — form field · `csrf` — form field · `decision` — form field
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody]`
- **Error**: `OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `alphaai/models/enums/content_type.py` |
| `OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody` | `alphaai/errors/oauth_authorize_consent_oauth_authorize_consent_post_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.oauth_authorize_oauth_authorize_get

- **Route**: `GET /oauth/authorize`
- **Server**: `secondary`
- **Signature**: `def oauth_authorize_oauth_authorize_get(response_type: str, client_id: str, redirect_uri: str, code_challenge: str, code_challenge_method: str, *, scope: str | None = "tools.read", state: str | None = None, handoff: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `response_type`, `client_id`, `redirect_uri`, `code_challenge`, `code_challenge_method`
- **Params**: `response_type` — query · `client_id` — query · `redirect_uri` — query · `code_challenge` — query · `code_challenge_method` — query · `scope` — query · `state` — query · `handoff` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OauthAuthorizeOauthAuthorizeGetErrorBody]`
- **Error**: `OauthAuthorizeOauthAuthorizeGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OauthAuthorizeOauthAuthorizeGetErrorBody` | `alphaai/errors/oauth_authorize_oauth_authorize_get_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.oauth_introspect_oauth_introspect_post

- **Route**: `POST /oauth/introspect`
- **Server**: `secondary`
- **Signature**: `def oauth_introspect_oauth_introspect_post(content_type: ContentTypeOrStr, token: str, *, x_internal_ts: str | None = None, x_internal_sig: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`, `token`
- **Params**: `content_type` — header `Content-Type` · `x_internal_ts` — header `X-Internal-Ts` · `x_internal_sig` — header `X-Internal-Sig` · `token` — form field
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OauthIntrospectOauthIntrospectPostErrorBody]`
- **Error**: `OauthIntrospectOauthIntrospectPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `alphaai/models/enums/content_type.py` |
| `OauthIntrospectOauthIntrospectPostErrorBody` | `alphaai/errors/oauth_introspect_oauth_introspect_post_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.oauth_register_oauth_register_post

- **Route**: `POST /oauth/register`
- **Server**: `secondary`
- **Signature**: `def oauth_register_oauth_register_post(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.o_auth.oauth_revoke_oauth_revoke_post

- **Route**: `POST /oauth/revoke`
- **Server**: `secondary`
- **Signature**: `def oauth_revoke_oauth_revoke_post(content_type: ContentTypeOrStr, token: str, *, client_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`, `token`
- **Params**: `content_type` — header `Content-Type` · `token` — form field · `client_id` — form field
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OauthRevokeOauthRevokePostErrorBody]`
- **Error**: `OauthRevokeOauthRevokePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `alphaai/models/enums/content_type.py` |
| `OauthRevokeOauthRevokePostErrorBody` | `alphaai/errors/oauth_revoke_oauth_revoke_post_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

### client.o_auth.oauth_token_oauth_token_post

- **Route**: `POST /oauth/token`
- **Server**: `secondary`
- **Signature**: `def oauth_token_oauth_token_post(content_type: ContentTypeOrStr, *, grant_type: str | None = None, code: str | None = None, code_verifier: str | None = None, redirect_uri: str | None = None, refresh_token: str | None = None, client_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`
- **Params**: `content_type` — header `Content-Type` · `grant_type` — form field · `code` — form field · `code_verifier` — form field · `redirect_uri` — form field · `refresh_token` — form field · `client_id` — form field
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OauthTokenOauthTokenPostErrorBody]`
- **Error**: `OauthTokenOauthTokenPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `alphaai/models/enums/content_type.py` |
| `OauthTokenOauthTokenPostErrorBody` | `alphaai/errors/oauth_token_oauth_token_post_error.py` |
| `HttpValidationError` | `alphaai/models/http_validation_error.py` |

