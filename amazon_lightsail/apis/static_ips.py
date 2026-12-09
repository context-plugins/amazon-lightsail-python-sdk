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
from ..errors.allocate_static_ip2_error import AllocateStaticIp2ErrorBody, allocate_static_ip2_error_mapper
from ..errors.attach_static_ip_error import AttachStaticIpErrorBody, attach_static_ip_error_mapper
from ..errors.detach_static_ip_error import DetachStaticIpErrorBody, detach_static_ip_error_mapper
from ..errors.get_static_ip_error import GetStaticIpErrorBody, get_static_ip_error_mapper
from ..errors.get_static_ips_error import GetStaticIpsErrorBody, get_static_ips_error_mapper
from ..errors.release_static_ip2_error import ReleaseStaticIp2ErrorBody, release_static_ip2_error_mapper
from ..models.enums.x_amz_target_allocate_static_ip import XAmzTargetAllocateStaticIpOrStr
from ..models.enums.x_amz_target_amazon_lightsail_static_ips_api import XAmzTargetAmazonLightsailStaticIpsApiOrStr
from ..models.enums.x_amz_target_detach_static_ip import XAmzTargetDetachStaticIpOrStr
from ..models.enums.x_amz_target_get_static_ip import XAmzTargetGetStaticIpOrStr
from ..models.enums.x_amz_target_get_static_ips import XAmzTargetGetStaticIpsOrStr
from ..models.enums.x_amz_target_release_static_ip import XAmzTargetReleaseStaticIpOrStr
from ..server.server import Server


class StaticIps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StaticIpsWithRawResponse(client, server, auth)

    def allocate_static_ip2(
        self, x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Allocates a static IP address.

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
        return unwrap(self._with_raw_response.allocate_static_ip2(x_amz_target, request_options=request_options))

    def attach_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a static IP address to a specific Amazon Lightsail instance.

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
        return unwrap(self._with_raw_response.attach_static_ip(x_amz_target, request_options=request_options))

    def detach_static_ip(
        self, x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Detaches a static IP from the Amazon Lightsail instance to which it is attached.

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
        return unwrap(self._with_raw_response.detach_static_ip(x_amz_target, request_options=request_options))

    def get_static_ip(
        self, x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an Amazon Lightsail static IP.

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
        return unwrap(self._with_raw_response.get_static_ip(x_amz_target, request_options=request_options))

    def get_static_ips(
        self, x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all static IPs in the user's account.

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
        return unwrap(self._with_raw_response.get_static_ips(x_amz_target, request_options=request_options))

    def release_static_ip2(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specific static IP from your account.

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
        return unwrap(self._with_raw_response.release_static_ip2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> StaticIpsWithRawResponse:
        return self._with_raw_response


class AsyncStaticIps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStaticIpsWithRawResponse(client, server, auth)

    async def allocate_static_ip2(
        self, x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Allocates a static IP address.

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
        return unwrap(await self._with_raw_response.allocate_static_ip2(x_amz_target, request_options=request_options))

    async def attach_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a static IP address to a specific Amazon Lightsail instance.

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
        return unwrap(await self._with_raw_response.attach_static_ip(x_amz_target, request_options=request_options))

    async def detach_static_ip(
        self, x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Detaches a static IP from the Amazon Lightsail instance to which it is attached.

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
        return unwrap(await self._with_raw_response.detach_static_ip(x_amz_target, request_options=request_options))

    async def get_static_ip(
        self, x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an Amazon Lightsail static IP.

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
        return unwrap(await self._with_raw_response.get_static_ip(x_amz_target, request_options=request_options))

    async def get_static_ips(
        self, x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all static IPs in the user's account.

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
        return unwrap(await self._with_raw_response.get_static_ips(x_amz_target, request_options=request_options))

    async def release_static_ip2(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specific static IP from your account.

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
        return unwrap(await self._with_raw_response.release_static_ip2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStaticIpsWithRawResponse:
        return self._with_raw_response


class StaticIpsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def allocate_static_ip2(
        self, x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AllocateStaticIp2ErrorBody]:
        """Allocates a static IP address.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AllocateStaticIp"),
            headers=[
                param[XAmzTargetAllocateStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=allocate_static_ip2_error_mapper,
            request_options=request_options,
        )

    def attach_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachStaticIpErrorBody]:
        """Attaches a static IP address to a specific Amazon Lightsail instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachStaticIp"),
            headers=[
                param[XAmzTargetAmazonLightsailStaticIpsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_static_ip_error_mapper,
            request_options=request_options,
        )

    def detach_static_ip(
        self, x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachStaticIpErrorBody]:
        """Detaches a static IP from the Amazon Lightsail instance to which it is attached.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachStaticIp"),
            headers=[
                param[XAmzTargetDetachStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_static_ip_error_mapper,
            request_options=request_options,
        )

    def get_static_ip(
        self, x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStaticIpErrorBody]:
        """Returns information about an Amazon Lightsail static IP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStaticIp"),
            headers=[
                param[XAmzTargetGetStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_static_ip_error_mapper,
            request_options=request_options,
        )

    def get_static_ips(
        self, x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStaticIpsErrorBody]:
        """Returns information about all static IPs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStaticIps"),
            headers=[
                param[XAmzTargetGetStaticIpsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_static_ips_error_mapper,
            request_options=request_options,
        )

    def release_static_ip2(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReleaseStaticIp2ErrorBody]:
        """Deletes a specific static IP from your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReleaseStaticIp"),
            headers=[
                param[XAmzTargetReleaseStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=release_static_ip2_error_mapper,
            request_options=request_options,
        )


class AsyncStaticIpsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def allocate_static_ip2(
        self, x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AllocateStaticIp2ErrorBody]:
        """Allocates a static IP address.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AllocateStaticIp"),
            headers=[
                param[XAmzTargetAllocateStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=allocate_static_ip2_error_mapper,
            request_options=request_options,
        )

    async def attach_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachStaticIpErrorBody]:
        """Attaches a static IP address to a specific Amazon Lightsail instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachStaticIp"),
            headers=[
                param[XAmzTargetAmazonLightsailStaticIpsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_static_ip_error_mapper,
            request_options=request_options,
        )

    async def detach_static_ip(
        self, x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachStaticIpErrorBody]:
        """Detaches a static IP from the Amazon Lightsail instance to which it is attached.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachStaticIp"),
            headers=[
                param[XAmzTargetDetachStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_static_ip_error_mapper,
            request_options=request_options,
        )

    async def get_static_ip(
        self, x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStaticIpErrorBody]:
        """Returns information about an Amazon Lightsail static IP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStaticIp"),
            headers=[
                param[XAmzTargetGetStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_static_ip_error_mapper,
            request_options=request_options,
        )

    async def get_static_ips(
        self, x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStaticIpsErrorBody]:
        """Returns information about all static IPs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStaticIps"),
            headers=[
                param[XAmzTargetGetStaticIpsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_static_ips_error_mapper,
            request_options=request_options,
        )

    async def release_static_ip2(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReleaseStaticIp2ErrorBody]:
        """Deletes a specific static IP from your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReleaseStaticIp"),
            headers=[
                param[XAmzTargetReleaseStaticIpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=release_static_ip2_error_mapper,
            request_options=request_options,
        )
