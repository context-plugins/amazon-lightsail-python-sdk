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
from ..errors.get_cost_estimate_error import GetCostEstimateErrorBody, get_cost_estimate_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_cost_estimate_api import XAmzTargetAmazonLightsailCostEstimateApiOrStr
from ..server.server import Server


class CostEstimateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CostEstimateApiWithRawResponse(client, server, auth)

    def get_cost_estimate(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for
        a resource that has been deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_cost_estimate(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CostEstimateApiWithRawResponse:
        return self._with_raw_response


class AsyncCostEstimateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCostEstimateApiWithRawResponse(client, server, auth)

    async def get_cost_estimate(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for
        a resource that has been deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_cost_estimate(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCostEstimateApiWithRawResponse:
        return self._with_raw_response


class CostEstimateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_cost_estimate(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostEstimateErrorBody]:
        """Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for
        a resource that has been deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostEstimate"),
            headers=[
                param[XAmzTargetAmazonLightsailCostEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_estimate_error_mapper,
            request_options=request_options,
        )


class AsyncCostEstimateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_cost_estimate(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostEstimateErrorBody]:
        """Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for
        a resource that has been deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostEstimate"),
            headers=[
                param[XAmzTargetAmazonLightsailCostEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_estimate_error_mapper,
            request_options=request_options,
        )
