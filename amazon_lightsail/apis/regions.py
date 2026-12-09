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
from ..errors.get_regions_error import GetRegionsErrorBody, get_regions_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_regions_api import XAmzTargetAmazonLightsailRegionsApiOrStr
from ..server.server import Server


class Regions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegionsWithRawResponse(client, server, auth)

    def get_regions(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all valid regions for Amazon Lightsail. Use the include availability zones parameter to
        also return the Availability Zones in a region.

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
        return unwrap(self._with_raw_response.get_regions(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RegionsWithRawResponse:
        return self._with_raw_response


class AsyncRegions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegionsWithRawResponse(client, server, auth)

    async def get_regions(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all valid regions for Amazon Lightsail. Use the include availability zones parameter to
        also return the Availability Zones in a region.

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
        return unwrap(await self._with_raw_response.get_regions(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRegionsWithRawResponse:
        return self._with_raw_response


class RegionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_regions(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegionsErrorBody]:
        """Returns a list of all valid regions for Amazon Lightsail. Use the include availability zones parameter to
        also return the Availability Zones in a region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegions"),
            headers=[
                param[XAmzTargetAmazonLightsailRegionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_regions_error_mapper,
            request_options=request_options,
        )


class AsyncRegionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_regions(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegionsErrorBody]:
        """Returns a list of all valid regions for Amazon Lightsail. Use the include availability zones parameter to
        also return the Availability Zones in a region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegions"),
            headers=[
                param[XAmzTargetAmazonLightsailRegionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_regions_error_mapper,
            request_options=request_options,
        )
