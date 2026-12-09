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
from ..errors.attach_disk_error import AttachDiskErrorBody, attach_disk_error_mapper
from ..errors.create_disk_error import CreateDiskErrorBody, create_disk_error_mapper
from ..errors.delete_disk_error import DeleteDiskErrorBody, delete_disk_error_mapper
from ..errors.detach_disk_error import DetachDiskErrorBody, detach_disk_error_mapper
from ..errors.get_disk_error import GetDiskErrorBody, get_disk_error_mapper
from ..errors.get_disks_error import GetDisksErrorBody, get_disks_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_blockstorage_api import XAmzTargetAmazonLightsailBlockstorageApiOrStr
from ..models.enums.x_amz_target_create_disk import XAmzTargetCreateDiskOrStr
from ..models.enums.x_amz_target_delete_disk import XAmzTargetDeleteDiskOrStr
from ..models.enums.x_amz_target_detach_disk import XAmzTargetDetachDiskOrStr
from ..models.enums.x_amz_target_get_disk import XAmzTargetGetDiskOrStr
from ..models.enums.x_amz_target_get_disks import XAmzTargetGetDisksOrStr
from ..server.server import Server


class Blockstorage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BlockstorageWithRawResponse(client, server, auth)

    def attach_disk(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with
        the specified disk name. The attach disk operation supports tag-based access control via resource tags applied
        to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.attach_disk(x_amz_target, request_options=request_options))

    def create_disk(
        self, x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability
        Zone (us-east-2a). The create disk operation supports tag-based access control via request tags. For more
        information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_disk(x_amz_target, request_options=request_options))

    def delete_disk(
        self, x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified block storage disk. The disk must be in the available state (not attached to a
        Lightsail instance). The disk may remain in the deleting state for several minutes. The delete disk operation
        supports tag-based access control via resource tags applied to the resource identified by disk name. For more
        information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.delete_disk(x_amz_target, request_options=request_options))

    def detach_disk(
        self, x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the
        device within your operating system before stopping the instance and detaching the disk. The detach disk
        operation supports tag-based access control via resource tags applied to the resource identified by disk name.
        For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.detach_disk(x_amz_target, request_options=request_options))

    def get_disk(
        self, x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific block storage disk.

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
        return unwrap(self._with_raw_response.get_disk(x_amz_target, request_options=request_options))

    def get_disks(
        self, x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all block storage disks in your AWS account and region.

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
        return unwrap(self._with_raw_response.get_disks(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BlockstorageWithRawResponse:
        return self._with_raw_response


class AsyncBlockstorage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBlockstorageWithRawResponse(client, server, auth)

    async def attach_disk(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with
        the specified disk name. The attach disk operation supports tag-based access control via resource tags applied
        to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.attach_disk(x_amz_target, request_options=request_options))

    async def create_disk(
        self, x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability
        Zone (us-east-2a). The create disk operation supports tag-based access control via request tags. For more
        information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.create_disk(x_amz_target, request_options=request_options))

    async def delete_disk(
        self, x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified block storage disk. The disk must be in the available state (not attached to a
        Lightsail instance). The disk may remain in the deleting state for several minutes. The delete disk operation
        supports tag-based access control via resource tags applied to the resource identified by disk name. For more
        information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.delete_disk(x_amz_target, request_options=request_options))

    async def detach_disk(
        self, x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the
        device within your operating system before stopping the instance and detaching the disk. The detach disk
        operation supports tag-based access control via resource tags applied to the resource identified by disk name.
        For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.detach_disk(x_amz_target, request_options=request_options))

    async def get_disk(
        self, x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific block storage disk.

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
        return unwrap(await self._with_raw_response.get_disk(x_amz_target, request_options=request_options))

    async def get_disks(
        self, x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all block storage disks in your AWS account and region.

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
        return unwrap(await self._with_raw_response.get_disks(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBlockstorageWithRawResponse:
        return self._with_raw_response


class BlockstorageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_disk(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachDiskErrorBody]:
        """Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with
        the specified disk name. The attach disk operation supports tag-based access control via resource tags applied
        to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachDisk"),
            headers=[
                param[XAmzTargetAmazonLightsailBlockstorageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_disk_error_mapper,
            request_options=request_options,
        )

    def create_disk(
        self, x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDiskErrorBody]:
        """Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability
        Zone (us-east-2a). The create disk operation supports tag-based access control via request tags. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDisk"),
            headers=[
                param[XAmzTargetCreateDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_disk_error_mapper,
            request_options=request_options,
        )

    def delete_disk(
        self, x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDiskErrorBody]:
        """Deletes the specified block storage disk. The disk must be in the available state (not attached to a
        Lightsail instance). The disk may remain in the deleting state for several minutes. The delete disk operation
        supports tag-based access control via resource tags applied to the resource identified by disk name. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDisk"),
            headers=[
                param[XAmzTargetDeleteDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_disk_error_mapper,
            request_options=request_options,
        )

    def detach_disk(
        self, x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachDiskErrorBody]:
        """Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the
        device within your operating system before stopping the instance and detaching the disk. The detach disk
        operation supports tag-based access control via resource tags applied to the resource identified by disk name.
        For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachDisk"),
            headers=[
                param[XAmzTargetDetachDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_disk_error_mapper,
            request_options=request_options,
        )

    def get_disk(
        self, x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskErrorBody]:
        """Returns information about a specific block storage disk.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDisk"),
            headers=[
                param[XAmzTargetGetDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_disk_error_mapper,
            request_options=request_options,
        )

    def get_disks(
        self, x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDisksErrorBody]:
        """Returns information about all block storage disks in your AWS account and region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDisks"),
            headers=[
                param[XAmzTargetGetDisksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_disks_error_mapper,
            request_options=request_options,
        )


class AsyncBlockstorageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_disk(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachDiskErrorBody]:
        """Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with
        the specified disk name. The attach disk operation supports tag-based access control via resource tags applied
        to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachDisk"),
            headers=[
                param[XAmzTargetAmazonLightsailBlockstorageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_disk_error_mapper,
            request_options=request_options,
        )

    async def create_disk(
        self, x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDiskErrorBody]:
        """Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability
        Zone (us-east-2a). The create disk operation supports tag-based access control via request tags. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDisk"),
            headers=[
                param[XAmzTargetCreateDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_disk_error_mapper,
            request_options=request_options,
        )

    async def delete_disk(
        self, x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDiskErrorBody]:
        """Deletes the specified block storage disk. The disk must be in the available state (not attached to a
        Lightsail instance). The disk may remain in the deleting state for several minutes. The delete disk operation
        supports tag-based access control via resource tags applied to the resource identified by disk name. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDisk"),
            headers=[
                param[XAmzTargetDeleteDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_disk_error_mapper,
            request_options=request_options,
        )

    async def detach_disk(
        self, x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachDiskErrorBody]:
        """Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the
        device within your operating system before stopping the instance and detaching the disk. The detach disk
        operation supports tag-based access control via resource tags applied to the resource identified by disk name.
        For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachDisk"),
            headers=[
                param[XAmzTargetDetachDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_disk_error_mapper,
            request_options=request_options,
        )

    async def get_disk(
        self, x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskErrorBody]:
        """Returns information about a specific block storage disk.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDisk"),
            headers=[
                param[XAmzTargetGetDiskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_disk_error_mapper,
            request_options=request_options,
        )

    async def get_disks(
        self, x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDisksErrorBody]:
        """Returns information about all block storage disks in your AWS account and region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDisks"),
            headers=[
                param[XAmzTargetGetDisksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_disks_error_mapper,
            request_options=request_options,
        )
