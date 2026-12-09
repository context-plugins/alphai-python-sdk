<!-- Generated file — do not edit; regenerated with the SDK. -->

# WellKnown — operations

Accessor: `client.well_known` · Source: `alphaai/apis/well_known.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.well_known.oauth_authorization_server_well_known_oauth_authorization_server_get

- **Route**: `GET /.well-known/oauth-authorization-server`
- **Server**: `secondary`
- **Signature**: `def oauth_authorization_server_well_known_oauth_authorization_server_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.well_known.oauth_authorization_server_well_known_oauth_authorization_server_mcp_get

- **Route**: `GET /.well-known/oauth-authorization-server/mcp`
- **Server**: `secondary`
- **Signature**: `def oauth_authorization_server_well_known_oauth_authorization_server_mcp_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.well_known.oauth_protected_resource_well_known_oauth_protected_resource_get

- **Route**: `GET /.well-known/oauth-protected-resource`
- **Server**: `secondary`
- **Signature**: `def oauth_protected_resource_well_known_oauth_protected_resource_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.well_known.oauth_protected_resource_well_known_oauth_protected_resource_mcp_get

- **Route**: `GET /.well-known/oauth-protected-resource/mcp`
- **Server**: `secondary`
- **Signature**: `def oauth_protected_resource_well_known_oauth_protected_resource_mcp_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

