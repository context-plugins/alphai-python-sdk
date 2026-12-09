from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.internal_list_user_grants_oauth_internal_users_user_id_grants_get_error import (
    InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody,
    internal_list_user_grants_oauth_internal_users_user_id_grants_get_error_mapper,
)
from ..errors.internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete_error import (
    InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody,
    internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete_error_mapper,
)
from ..errors.oauth_authorize_consent_oauth_authorize_consent_post_error import (
    OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody,
    oauth_authorize_consent_oauth_authorize_consent_post_error_mapper,
)
from ..errors.oauth_authorize_oauth_authorize_get_error import (
    OauthAuthorizeOauthAuthorizeGetErrorBody,
    oauth_authorize_oauth_authorize_get_error_mapper,
)
from ..errors.oauth_introspect_oauth_introspect_post_error import (
    OauthIntrospectOauthIntrospectPostErrorBody,
    oauth_introspect_oauth_introspect_post_error_mapper,
)
from ..errors.oauth_revoke_oauth_revoke_post_error import (
    OauthRevokeOauthRevokePostErrorBody,
    oauth_revoke_oauth_revoke_post_error_mapper,
)
from ..errors.oauth_token_oauth_token_post_error import (
    OauthTokenOauthTokenPostErrorBody,
    oauth_token_oauth_token_post_error_mapper,
)
from ..models.enums.content_type import ContentTypeOrStr
from ..server.server import Server


class OAuth:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = OAuthWithRawResponse(client, server)

    def internal_list_user_grants_oauth_internal_users_user_id_grants_get(
        self,
        user_id: int,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.internal_list_user_grants_oauth_internal_users_user_id_grants_get(
                user_id, x_internal_ts=x_internal_ts, x_internal_sig=x_internal_sig, request_options=request_options
            ),
        )

    def internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
        self,
        user_id: int,
        client_id: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            user_id: Value sent with the request.
            client_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
                user_id,
                client_id,
                x_internal_ts=x_internal_ts,
                x_internal_sig=x_internal_sig,
                request_options=request_options,
            ),
        )

    def oauth_authorize_consent_oauth_authorize_consent_post(
        self,
        content_type: ContentTypeOrStr,
        intent: str,
        csrf: str,
        decision: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            intent: Value sent with the request.
            csrf: Value sent with the request.
            decision: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.oauth_authorize_consent_oauth_authorize_consent_post(
                content_type, intent, csrf, decision, request_options=request_options
            ),
        )

    def oauth_authorize_oauth_authorize_get(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        code_challenge: str,
        code_challenge_method: str,
        *,
        scope: str | None = "tools.read",
        state: str | None = None,
        handoff: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            response_type: Value sent with the request.
            client_id: Value sent with the request.
            redirect_uri: Value sent with the request.
            code_challenge: Value sent with the request.
            code_challenge_method: Value sent with the request.
            scope: Value sent with the request.
            state: Value sent with the request.
            handoff: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.oauth_authorize_oauth_authorize_get(
                response_type,
                client_id,
                redirect_uri,
                code_challenge,
                code_challenge_method,
                scope=scope,
                state=state,
                handoff=handoff,
                request_options=request_options,
            ),
        )

    def oauth_introspect_oauth_introspect_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """RFC 7662 introspection — INTERNAL ONLY.

        Per RFC 7662 §2.1 this endpoint must authenticate the caller. We require an HMAC over ``f'{ts}:{token}'`` using
        ``MCP_BACKEND_SHARED_SECRET`` in headers ``X-Internal-Sig`` + ``X-Internal-Ts``. Public OAuth clients are
        expected to use the JWT directly (audience/issuer validation gives them everything they need); this endpoint
        exists for the backend's own use.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.oauth_introspect_oauth_introspect_post(
                content_type,
                token,
                x_internal_ts=x_internal_ts,
                x_internal_sig=x_internal_sig,
                request_options=request_options,
            ),
        )

    def oauth_register_oauth_register_post(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.oauth_register_oauth_register_post(request_options=request_options))

    def oauth_revoke_oauth_revoke_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        client_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.oauth_revoke_oauth_revoke_post(
                content_type, token, client_id=client_id, request_options=request_options
            ),
        )

    def oauth_token_oauth_token_post(
        self,
        content_type: ContentTypeOrStr,
        *,
        grant_type: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        client_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            grant_type: Value sent with the request.
            code: Value sent with the request.
            code_verifier: Value sent with the request.
            redirect_uri: Value sent with the request.
            refresh_token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.oauth_token_oauth_token_post(
                content_type,
                grant_type=grant_type,
                code=code,
                code_verifier=code_verifier,
                redirect_uri=redirect_uri,
                refresh_token=refresh_token,
                client_id=client_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OAuthWithRawResponse:
        return self._with_raw_response


class AsyncOAuth:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncOAuthWithRawResponse(client, server)

    async def internal_list_user_grants_oauth_internal_users_user_id_grants_get(
        self,
        user_id: int,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.internal_list_user_grants_oauth_internal_users_user_id_grants_get(
                user_id, x_internal_ts=x_internal_ts, x_internal_sig=x_internal_sig, request_options=request_options
            ),
        )

    async def internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
        self,
        user_id: int,
        client_id: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            user_id: Value sent with the request.
            client_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
                user_id,
                client_id,
                x_internal_ts=x_internal_ts,
                x_internal_sig=x_internal_sig,
                request_options=request_options,
            ),
        )

    async def oauth_authorize_consent_oauth_authorize_consent_post(
        self,
        content_type: ContentTypeOrStr,
        intent: str,
        csrf: str,
        decision: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            intent: Value sent with the request.
            csrf: Value sent with the request.
            decision: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.oauth_authorize_consent_oauth_authorize_consent_post(
                content_type, intent, csrf, decision, request_options=request_options
            ),
        )

    async def oauth_authorize_oauth_authorize_get(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        code_challenge: str,
        code_challenge_method: str,
        *,
        scope: str | None = "tools.read",
        state: str | None = None,
        handoff: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            response_type: Value sent with the request.
            client_id: Value sent with the request.
            redirect_uri: Value sent with the request.
            code_challenge: Value sent with the request.
            code_challenge_method: Value sent with the request.
            scope: Value sent with the request.
            state: Value sent with the request.
            handoff: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.oauth_authorize_oauth_authorize_get(
                response_type,
                client_id,
                redirect_uri,
                code_challenge,
                code_challenge_method,
                scope=scope,
                state=state,
                handoff=handoff,
                request_options=request_options,
            ),
        )

    async def oauth_introspect_oauth_introspect_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """RFC 7662 introspection — INTERNAL ONLY.

        Per RFC 7662 §2.1 this endpoint must authenticate the caller. We require an HMAC over ``f'{ts}:{token}'`` using
        ``MCP_BACKEND_SHARED_SECRET`` in headers ``X-Internal-Sig`` + ``X-Internal-Ts``. Public OAuth clients are
        expected to use the JWT directly (audience/issuer validation gives them everything they need); this endpoint
        exists for the backend's own use.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.oauth_introspect_oauth_introspect_post(
                content_type,
                token,
                x_internal_ts=x_internal_ts,
                x_internal_sig=x_internal_sig,
                request_options=request_options,
            ),
        )

    async def oauth_register_oauth_register_post(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.oauth_register_oauth_register_post(request_options=request_options))

    async def oauth_revoke_oauth_revoke_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        client_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.oauth_revoke_oauth_revoke_post(
                content_type, token, client_id=client_id, request_options=request_options
            ),
        )

    async def oauth_token_oauth_token_post(
        self,
        content_type: ContentTypeOrStr,
        *,
        grant_type: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        client_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            grant_type: Value sent with the request.
            code: Value sent with the request.
            code_verifier: Value sent with the request.
            redirect_uri: Value sent with the request.
            refresh_token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.oauth_token_oauth_token_post(
                content_type,
                grant_type=grant_type,
                code=code,
                code_verifier=code_verifier,
                redirect_uri=redirect_uri,
                refresh_token=refresh_token,
                client_id=client_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOAuthWithRawResponse:
        return self._with_raw_response


class OAuthWithRawResponse(BaseRawResponse[RawClient, Server]):
    def internal_list_user_grants_oauth_internal_users_user_id_grants_get(
        self,
        user_id: int,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/oauth/internal/users/{user_id}/grants"),
            path_params=[param[int]("user_id", user_id)],
            headers=[
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
            ],
            decoder=json_decoder[Any],
            error_mapper=internal_list_user_grants_oauth_internal_users_user_id_grants_get_error_mapper,
            request_options=request_options,
        )

    def internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
        self,
        user_id: int,
        client_id: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            user_id: Value sent with the request.
            client_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/oauth/internal/users/{user_id}/grants/{client_id}"),
            path_params=[param[int]("user_id", user_id), param[str]("client_id", client_id)],
            headers=[
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete_error_mapper,
            request_options=request_options,
        )

    def oauth_authorize_consent_oauth_authorize_consent_post(
        self,
        content_type: ContentTypeOrStr,
        intent: str,
        csrf: str,
        decision: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            intent: Value sent with the request.
            csrf: Value sent with the request.
            decision: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/authorize/consent"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("intent", intent), param[str]("csrf", csrf), param[str]("decision", decision)),
            decoder=json_decoder[Any],
            error_mapper=oauth_authorize_consent_oauth_authorize_consent_post_error_mapper,
            request_options=request_options,
        )

    def oauth_authorize_oauth_authorize_get(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        code_challenge: str,
        code_challenge_method: str,
        *,
        scope: str | None = "tools.read",
        state: str | None = None,
        handoff: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthAuthorizeOauthAuthorizeGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            response_type: Value sent with the request.
            client_id: Value sent with the request.
            redirect_uri: Value sent with the request.
            code_challenge: Value sent with the request.
            code_challenge_method: Value sent with the request.
            scope: Value sent with the request.
            state: Value sent with the request.
            handoff: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/oauth/authorize"),
            query_params=[
                param[str]("response_type", response_type),
                param[str]("client_id", client_id),
                param[str]("redirect_uri", redirect_uri),
                param[str]("code_challenge", code_challenge),
                param[str]("code_challenge_method", code_challenge_method),
                param[str | None]("scope", scope),
                param[str | None]("state", state),
                param[str | None]("handoff", handoff),
            ],
            decoder=json_decoder[Any],
            error_mapper=oauth_authorize_oauth_authorize_get_error_mapper,
            request_options=request_options,
        )

    def oauth_introspect_oauth_introspect_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthIntrospectOauthIntrospectPostErrorBody]:
        """RFC 7662 introspection — INTERNAL ONLY.

        Per RFC 7662 §2.1 this endpoint must authenticate the caller. We require an HMAC over ``f'{ts}:{token}'`` using
        ``MCP_BACKEND_SHARED_SECRET`` in headers ``X-Internal-Sig`` + ``X-Internal-Ts``. Public OAuth clients are
        expected to use the JWT directly (audience/issuer validation gives them everything they need); this endpoint
        exists for the backend's own use.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/introspect"),
            headers=[
                param[ContentTypeOrStr]("Content-Type", content_type),
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=form_body(param[str]("token", token)),
            decoder=json_decoder[Any],
            error_mapper=oauth_introspect_oauth_introspect_post_error_mapper,
            request_options=request_options,
        )

    def oauth_register_oauth_register_post(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def oauth_revoke_oauth_revoke_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        client_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthRevokeOauthRevokePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/revoke"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("token", token), param[str | None]("client_id", client_id)),
            decoder=json_decoder[Any],
            error_mapper=oauth_revoke_oauth_revoke_post_error_mapper,
            request_options=request_options,
        )

    def oauth_token_oauth_token_post(
        self,
        content_type: ContentTypeOrStr,
        *,
        grant_type: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        client_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthTokenOauthTokenPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            grant_type: Value sent with the request.
            code: Value sent with the request.
            code_verifier: Value sent with the request.
            redirect_uri: Value sent with the request.
            refresh_token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/token"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("grant_type", grant_type),
                param[str | None]("code", code),
                param[str | None]("code_verifier", code_verifier),
                param[str | None]("redirect_uri", redirect_uri),
                param[str | None]("refresh_token", refresh_token),
                param[str | None]("client_id", client_id),
            ),
            decoder=json_decoder[Any],
            error_mapper=oauth_token_oauth_token_post_error_mapper,
            request_options=request_options,
        )


class AsyncOAuthWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def internal_list_user_grants_oauth_internal_users_user_id_grants_get(
        self,
        user_id: int,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, InternalListUserGrantsOauthInternalUsersUserIdGrantsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/oauth/internal/users/{user_id}/grants"),
            path_params=[param[int]("user_id", user_id)],
            headers=[
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=internal_list_user_grants_oauth_internal_users_user_id_grants_get_error_mapper,
            request_options=request_options,
        )

    async def internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete(
        self,
        user_id: int,
        client_id: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, InternalRevokeUserGrantOauthInternalUsersUserIdGrantsClientIdDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            user_id: Value sent with the request.
            client_id: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/oauth/internal/users/{user_id}/grants/{client_id}"),
            path_params=[param[int]("user_id", user_id), param[str]("client_id", client_id)],
            headers=[
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=internal_revoke_user_grant_oauth_internal_users_user_id_grants_client_id_delete_error_mapper,
            request_options=request_options,
        )

    async def oauth_authorize_consent_oauth_authorize_consent_post(
        self,
        content_type: ContentTypeOrStr,
        intent: str,
        csrf: str,
        decision: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthAuthorizeConsentOauthAuthorizeConsentPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            intent: Value sent with the request.
            csrf: Value sent with the request.
            decision: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/authorize/consent"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("intent", intent), param[str]("csrf", csrf), param[str]("decision", decision)),
            decoder=async_json_decoder[Any],
            error_mapper=oauth_authorize_consent_oauth_authorize_consent_post_error_mapper,
            request_options=request_options,
        )

    async def oauth_authorize_oauth_authorize_get(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        code_challenge: str,
        code_challenge_method: str,
        *,
        scope: str | None = "tools.read",
        state: str | None = None,
        handoff: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthAuthorizeOauthAuthorizeGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            response_type: Value sent with the request.
            client_id: Value sent with the request.
            redirect_uri: Value sent with the request.
            code_challenge: Value sent with the request.
            code_challenge_method: Value sent with the request.
            scope: Value sent with the request.
            state: Value sent with the request.
            handoff: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/oauth/authorize"),
            query_params=[
                param[str]("response_type", response_type),
                param[str]("client_id", client_id),
                param[str]("redirect_uri", redirect_uri),
                param[str]("code_challenge", code_challenge),
                param[str]("code_challenge_method", code_challenge_method),
                param[str | None]("scope", scope),
                param[str | None]("state", state),
                param[str | None]("handoff", handoff),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=oauth_authorize_oauth_authorize_get_error_mapper,
            request_options=request_options,
        )

    async def oauth_introspect_oauth_introspect_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        x_internal_ts: str | None = None,
        x_internal_sig: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthIntrospectOauthIntrospectPostErrorBody]:
        """RFC 7662 introspection — INTERNAL ONLY.

        Per RFC 7662 §2.1 this endpoint must authenticate the caller. We require an HMAC over ``f'{ts}:{token}'`` using
        ``MCP_BACKEND_SHARED_SECRET`` in headers ``X-Internal-Sig`` + ``X-Internal-Ts``. Public OAuth clients are
        expected to use the JWT directly (audience/issuer validation gives them everything they need); this endpoint
        exists for the backend's own use.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            x_internal_ts: Value sent with the request.
            x_internal_sig: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/introspect"),
            headers=[
                param[ContentTypeOrStr]("Content-Type", content_type),
                param[str | None]("X-Internal-Ts", x_internal_ts),
                param[str | None]("X-Internal-Sig", x_internal_sig),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=form_body(param[str]("token", token)),
            decoder=async_json_decoder[Any],
            error_mapper=oauth_introspect_oauth_introspect_post_error_mapper,
            request_options=request_options,
        )

    async def oauth_register_oauth_register_post(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def oauth_revoke_oauth_revoke_post(
        self,
        content_type: ContentTypeOrStr,
        token: str,
        *,
        client_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthRevokeOauthRevokePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/revoke"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("token", token), param[str | None]("client_id", client_id)),
            decoder=async_json_decoder[Any],
            error_mapper=oauth_revoke_oauth_revoke_post_error_mapper,
            request_options=request_options,
        )

    async def oauth_token_oauth_token_post(
        self,
        content_type: ContentTypeOrStr,
        *,
        grant_type: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        client_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, OauthTokenOauthTokenPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            content_type: Value sent with the request.
            grant_type: Value sent with the request.
            code: Value sent with the request.
            code_verifier: Value sent with the request.
            redirect_uri: Value sent with the request.
            refresh_token: Value sent with the request.
            client_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/oauth/token"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("grant_type", grant_type),
                param[str | None]("code", code),
                param[str | None]("code_verifier", code_verifier),
                param[str | None]("redirect_uri", redirect_uri),
                param[str | None]("refresh_token", refresh_token),
                param[str | None]("client_id", client_id),
            ),
            decoder=async_json_decoder[Any],
            error_mapper=oauth_token_oauth_token_post_error_mapper,
            request_options=request_options,
        )
