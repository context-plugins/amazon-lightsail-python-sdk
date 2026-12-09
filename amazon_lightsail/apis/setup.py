from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.get_setup_history_error import GetSetupHistoryErrorBody, get_setup_history_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_setup_api import XAmzTargetAmazonLightsailSetupApiOrStr
from ..server.server import Server


class Setup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SetupWithRawResponse(client, server, auth)

    def get_setup_history(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information for five of the most recent SetupInstanceHttps requests that were ran on the
        target instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_setup_history(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SetupWithRawResponse:
        return self._with_raw_response


class AsyncSetup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSetupWithRawResponse(client, server, auth)

    async def get_setup_history(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information for five of the most recent SetupInstanceHttps requests that were ran on the
        target instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_setup_history(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSetupWithRawResponse:
        return self._with_raw_response


class SetupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_setup_history(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSetupHistoryErrorBody]:
        """Returns detailed information for five of the most recent SetupInstanceHttps requests that were ran on the
        target instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSetupHistory"),
            headers=[
                param[XAmzTargetAmazonLightsailSetupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_setup_history_error_mapper,
            request_options=request_options,
        )


class AsyncSetupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_setup_history(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSetupHistoryErrorBody]:
        """Returns detailed information for five of the most recent SetupInstanceHttps requests that were ran on the
        target instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSetupHistory"),
            headers=[
                param[XAmzTargetAmazonLightsailSetupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_setup_history_error_mapper,
            request_options=request_options,
        )
