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
from ..errors.get_bundles_error import GetBundlesErrorBody, get_bundles_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_bundles_api import XAmzTargetAmazonLightsailBundlesApiOrStr
from ..server.server import Server


class Bundles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BundlesWithRawResponse(client, server, auth)

    def get_bundles(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the bundles that you can apply to an Amazon Lightsail instance when you create it. A bundle describes
        the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of
        storage space, and monthly network data transfer quota. Bundles are referred to as instance plans in the
        Lightsail console.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bundles(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BundlesWithRawResponse:
        return self._with_raw_response


class AsyncBundles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBundlesWithRawResponse(client, server, auth)

    async def get_bundles(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the bundles that you can apply to an Amazon Lightsail instance when you create it. A bundle describes
        the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of
        storage space, and monthly network data transfer quota. Bundles are referred to as instance plans in the
        Lightsail console.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_bundles(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBundlesWithRawResponse:
        return self._with_raw_response


class BundlesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_bundles(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBundlesErrorBody]:
        """Returns the bundles that you can apply to an Amazon Lightsail instance when you create it. A bundle describes
        the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of
        storage space, and monthly network data transfer quota. Bundles are referred to as instance plans in the
        Lightsail console.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBundles"),
            headers=[
                param[XAmzTargetAmazonLightsailBundlesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bundles_error_mapper,
            request_options=request_options,
        )


class AsyncBundlesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_bundles(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBundlesErrorBody]:
        """Returns the bundles that you can apply to an Amazon Lightsail instance when you create it. A bundle describes
        the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of
        storage space, and monthly network data transfer quota. Bundles are referred to as instance plans in the
        Lightsail console.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBundles"),
            headers=[
                param[XAmzTargetAmazonLightsailBundlesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bundles_error_mapper,
            request_options=request_options,
        )
