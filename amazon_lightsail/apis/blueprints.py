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
from ..errors.get_blueprints_error import GetBlueprintsErrorBody, get_blueprints_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_blueprints_api import XAmzTargetAmazonLightsailBlueprintsApiOrStr
from ..server.server import Server


class Blueprints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BlueprintsWithRawResponse(client, server, auth)

    def get_blueprints(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of available instance images, or blueprints. You can use a blueprint to create a new
        instance already running a specific operating system, as well as a preinstalled app or development stack. The
        software each instance is running depends on the blueprint image you choose. Use active blueprints when creating
        new instances. Inactive blueprints are listed to support customers with existing instances and are not
        necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to
        operating system updates or new application releases.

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
        return unwrap(self._with_raw_response.get_blueprints(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BlueprintsWithRawResponse:
        return self._with_raw_response


class AsyncBlueprints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBlueprintsWithRawResponse(client, server, auth)

    async def get_blueprints(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of available instance images, or blueprints. You can use a blueprint to create a new
        instance already running a specific operating system, as well as a preinstalled app or development stack. The
        software each instance is running depends on the blueprint image you choose. Use active blueprints when creating
        new instances. Inactive blueprints are listed to support customers with existing instances and are not
        necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to
        operating system updates or new application releases.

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
        return unwrap(await self._with_raw_response.get_blueprints(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBlueprintsWithRawResponse:
        return self._with_raw_response


class BlueprintsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_blueprints(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBlueprintsErrorBody]:
        """Returns the list of available instance images, or blueprints. You can use a blueprint to create a new
        instance already running a specific operating system, as well as a preinstalled app or development stack. The
        software each instance is running depends on the blueprint image you choose. Use active blueprints when creating
        new instances. Inactive blueprints are listed to support customers with existing instances and are not
        necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to
        operating system updates or new application releases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlueprints"),
            headers=[
                param[XAmzTargetAmazonLightsailBlueprintsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_blueprints_error_mapper,
            request_options=request_options,
        )


class AsyncBlueprintsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_blueprints(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBlueprintsErrorBody]:
        """Returns the list of available instance images, or blueprints. You can use a blueprint to create a new
        instance already running a specific operating system, as well as a preinstalled app or development stack. The
        software each instance is running depends on the blueprint image you choose. Use active blueprints when creating
        new instances. Inactive blueprints are listed to support customers with existing instances and are not
        necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to
        operating system updates or new application releases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlueprints"),
            headers=[
                param[XAmzTargetAmazonLightsailBlueprintsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_blueprints_error_mapper,
            request_options=request_options,
        )
