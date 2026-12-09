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
from ..errors.allocate_static_ip_error import AllocateStaticIpErrorBody, allocate_static_ip_error_mapper
from ..errors.close_instance_public_ports2_error import (
    CloseInstancePublicPorts2ErrorBody,
    close_instance_public_ports2_error_mapper,
)
from ..errors.copy_snapshot_error import CopySnapshotErrorBody, copy_snapshot_error_mapper
from ..errors.download_default_key_pair2_error import (
    DownloadDefaultKeyPair2ErrorBody,
    download_default_key_pair2_error_mapper,
)
from ..errors.get_operation_error import GetOperationErrorBody, get_operation_error_mapper
from ..errors.get_operations_error import GetOperationsErrorBody, get_operations_error_mapper
from ..errors.get_operations_for_resource_error import (
    GetOperationsForResourceErrorBody,
    get_operations_for_resource_error_mapper,
)
from ..errors.is_vpc_peered2_error import IsVpcPeered2ErrorBody, is_vpc_peered2_error_mapper
from ..errors.open_instance_public_ports2_error import (
    OpenInstancePublicPorts2ErrorBody,
    open_instance_public_ports2_error_mapper,
)
from ..errors.peer_vpc2_error import PeerVpc2ErrorBody, peer_vpc2_error_mapper
from ..errors.reboot_instance2_error import RebootInstance2ErrorBody, reboot_instance2_error_mapper
from ..errors.reboot_relational_database_error import (
    RebootRelationalDatabaseErrorBody,
    reboot_relational_database_error_mapper,
)
from ..errors.release_static_ip_error import ReleaseStaticIpErrorBody, release_static_ip_error_mapper
from ..errors.unpeer_vpc2_error import UnpeerVpc2ErrorBody, unpeer_vpc2_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_operations_api import XAmzTargetAmazonLightsailOperationsApiOrStr
from ..models.enums.x_amz_target_close_instance_public_ports import XAmzTargetCloseInstancePublicPortsOrStr
from ..models.enums.x_amz_target_copy_snapshot import XAmzTargetCopySnapshotOrStr
from ..models.enums.x_amz_target_download_default_key_pair import XAmzTargetDownloadDefaultKeyPairOrStr
from ..models.enums.x_amz_target_get_operation import XAmzTargetGetOperationOrStr
from ..models.enums.x_amz_target_get_operations import XAmzTargetGetOperationsOrStr
from ..models.enums.x_amz_target_get_operations_for_resource import XAmzTargetGetOperationsForResourceOrStr
from ..models.enums.x_amz_target_is_vpc_peered import XAmzTargetIsVpcPeeredOrStr
from ..models.enums.x_amz_target_open_instance_public_ports import XAmzTargetOpenInstancePublicPortsOrStr
from ..models.enums.x_amz_target_peer_vpc import XAmzTargetPeerVpcOrStr
from ..models.enums.x_amz_target_reboot_instance import XAmzTargetRebootInstanceOrStr
from ..models.enums.x_amz_target_reboot_relational_database import XAmzTargetRebootRelationalDatabaseOrStr
from ..models.enums.x_amz_target_release_static_ip import XAmzTargetReleaseStaticIpOrStr
from ..models.enums.x_amz_target_unpeer_vpc import XAmzTargetUnpeerVpcOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def allocate_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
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
        return unwrap(self._with_raw_response.allocate_static_ip(x_amz_target, request_options=request_options))

    def close_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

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
        return unwrap(
            self._with_raw_response.close_instance_public_ports2(x_amz_target, request_options=request_options)
        )

    def copy_snapshot(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot
        of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic
        snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When
        copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name
        parameters. When copying an automatic snapshot, be sure to define the source region, source resource name,
        target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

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
        return unwrap(self._with_raw_response.copy_snapshot(x_amz_target, request_options=request_options))

    def download_default_key_pair2(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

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
        return unwrap(self._with_raw_response.download_default_key_pair2(x_amz_target, request_options=request_options))

    def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific operation. Operations include events such as when you create an
        instance, allocate a static IP, attach a static IP, and so on.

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
        return unwrap(self._with_raw_response.get_operation(x_amz_target, request_options=request_options))

    def get_operations(
        self, x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all operations. Results are returned from oldest to newest, up to a maximum of 200.
        Results can be paged by making each subsequent call to GetOperations use the maximum (last) statusChangedAt
        value from the previous request.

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
        return unwrap(self._with_raw_response.get_operations(x_amz_target, request_options=request_options))

    def get_operations_for_resource(
        self,
        x_amz_target: XAmzTargetGetOperationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets operations for a specific resource (an instance or a static IP).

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
        return unwrap(
            self._with_raw_response.get_operations_for_resource(x_amz_target, request_options=request_options)
        )

    def is_vpc_peered2(
        self, x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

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
        return unwrap(self._with_raw_response.is_vpc_peered2(x_amz_target, request_options=request_options))

    def open_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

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
        return unwrap(
            self._with_raw_response.open_instance_public_ports2(x_amz_target, request_options=request_options)
        )

    def peer_vpc2(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Peers the Lightsail VPC with the user's default VPC.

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
        return unwrap(self._with_raw_response.peer_vpc2(x_amz_target, request_options=request_options))

    def reboot_instance2(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(self._with_raw_response.reboot_instance2(x_amz_target, request_options=request_options))

    def reboot_relational_database(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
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
        return unwrap(self._with_raw_response.reboot_relational_database(x_amz_target, request_options=request_options))

    def release_static_ip(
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
        return unwrap(self._with_raw_response.release_static_ip(x_amz_target, request_options=request_options))

    def unpeer_vpc2(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Unpeers the Lightsail VPC from the user's default VPC.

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
        return unwrap(self._with_raw_response.unpeer_vpc2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def allocate_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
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
        return unwrap(await self._with_raw_response.allocate_static_ip(x_amz_target, request_options=request_options))

    async def close_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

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
        return unwrap(
            await self._with_raw_response.close_instance_public_ports2(x_amz_target, request_options=request_options)
        )

    async def copy_snapshot(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot
        of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic
        snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When
        copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name
        parameters. When copying an automatic snapshot, be sure to define the source region, source resource name,
        target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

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
        return unwrap(await self._with_raw_response.copy_snapshot(x_amz_target, request_options=request_options))

    async def download_default_key_pair2(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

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
        return unwrap(
            await self._with_raw_response.download_default_key_pair2(x_amz_target, request_options=request_options)
        )

    async def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific operation. Operations include events such as when you create an
        instance, allocate a static IP, attach a static IP, and so on.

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
        return unwrap(await self._with_raw_response.get_operation(x_amz_target, request_options=request_options))

    async def get_operations(
        self, x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all operations. Results are returned from oldest to newest, up to a maximum of 200.
        Results can be paged by making each subsequent call to GetOperations use the maximum (last) statusChangedAt
        value from the previous request.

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
        return unwrap(await self._with_raw_response.get_operations(x_amz_target, request_options=request_options))

    async def get_operations_for_resource(
        self,
        x_amz_target: XAmzTargetGetOperationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets operations for a specific resource (an instance or a static IP).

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
        return unwrap(
            await self._with_raw_response.get_operations_for_resource(x_amz_target, request_options=request_options)
        )

    async def is_vpc_peered2(
        self, x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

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
        return unwrap(await self._with_raw_response.is_vpc_peered2(x_amz_target, request_options=request_options))

    async def open_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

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
        return unwrap(
            await self._with_raw_response.open_instance_public_ports2(x_amz_target, request_options=request_options)
        )

    async def peer_vpc2(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Peers the Lightsail VPC with the user's default VPC.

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
        return unwrap(await self._with_raw_response.peer_vpc2(x_amz_target, request_options=request_options))

    async def reboot_instance2(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(await self._with_raw_response.reboot_instance2(x_amz_target, request_options=request_options))

    async def reboot_relational_database(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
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
        return unwrap(
            await self._with_raw_response.reboot_relational_database(x_amz_target, request_options=request_options)
        )

    async def release_static_ip(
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
        return unwrap(await self._with_raw_response.release_static_ip(x_amz_target, request_options=request_options))

    async def unpeer_vpc2(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Unpeers the Lightsail VPC from the user's default VPC.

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
        return unwrap(await self._with_raw_response.unpeer_vpc2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def allocate_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AllocateStaticIpErrorBody]:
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
                param[XAmzTargetAmazonLightsailOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=allocate_static_ip_error_mapper,
            request_options=request_options,
        )

    def close_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CloseInstancePublicPorts2ErrorBody]:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CloseInstancePublicPorts"),
            headers=[
                param[XAmzTargetCloseInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=close_instance_public_ports2_error_mapper,
            request_options=request_options,
        )

    def copy_snapshot(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CopySnapshotErrorBody]:
        """Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot
        of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic
        snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When
        copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name
        parameters. When copying an automatic snapshot, be sure to define the source region, source resource name,
        target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CopySnapshot"),
            headers=[
                param[XAmzTargetCopySnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_snapshot_error_mapper,
            request_options=request_options,
        )

    def download_default_key_pair2(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadDefaultKeyPair2ErrorBody]:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DownloadDefaultKeyPair"),
            headers=[
                param[XAmzTargetDownloadDefaultKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=download_default_key_pair2_error_mapper,
            request_options=request_options,
        )

    def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationErrorBody]:
        """Returns information about a specific operation. Operations include events such as when you create an
        instance, allocate a static IP, attach a static IP, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperation"),
            headers=[
                param[XAmzTargetGetOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_operation_error_mapper,
            request_options=request_options,
        )

    def get_operations(
        self, x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationsErrorBody]:
        """Returns information about all operations. Results are returned from oldest to newest, up to a maximum of 200.
        Results can be paged by making each subsequent call to GetOperations use the maximum (last) statusChangedAt
        value from the previous request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperations"),
            headers=[
                param[XAmzTargetGetOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_operations_error_mapper,
            request_options=request_options,
        )

    def get_operations_for_resource(
        self,
        x_amz_target: XAmzTargetGetOperationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOperationsForResourceErrorBody]:
        """Gets operations for a specific resource (an instance or a static IP).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperationsForResource"),
            headers=[
                param[XAmzTargetGetOperationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_operations_for_resource_error_mapper,
            request_options=request_options,
        )

    def is_vpc_peered2(
        self, x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsVpcPeered2ErrorBody]:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#IsVpcPeered"),
            headers=[
                param[XAmzTargetIsVpcPeeredOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=is_vpc_peered2_error_mapper,
            request_options=request_options,
        )

    def open_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenInstancePublicPorts2ErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OpenInstancePublicPorts"),
            headers=[
                param[XAmzTargetOpenInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=open_instance_public_ports2_error_mapper,
            request_options=request_options,
        )

    def peer_vpc2(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PeerVpc2ErrorBody]:
        """Peers the Lightsail VPC with the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PeerVpc"),
            headers=[
                param[XAmzTargetPeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=peer_vpc2_error_mapper,
            request_options=request_options,
        )

    def reboot_instance2(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootInstance2ErrorBody]:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootInstance"),
            headers=[
                param[XAmzTargetRebootInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_instance2_error_mapper,
            request_options=request_options,
        )

    def reboot_relational_database(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootRelationalDatabaseErrorBody]:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootRelationalDatabase"),
            headers=[
                param[XAmzTargetRebootRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_relational_database_error_mapper,
            request_options=request_options,
        )

    def release_static_ip(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReleaseStaticIpErrorBody]:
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
            error_mapper=release_static_ip_error_mapper,
            request_options=request_options,
        )

    def unpeer_vpc2(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnpeerVpc2ErrorBody]:
        """Unpeers the Lightsail VPC from the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnpeerVpc"),
            headers=[
                param[XAmzTargetUnpeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unpeer_vpc2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def allocate_static_ip(
        self,
        x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AllocateStaticIpErrorBody]:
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
                param[XAmzTargetAmazonLightsailOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=allocate_static_ip_error_mapper,
            request_options=request_options,
        )

    async def close_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CloseInstancePublicPorts2ErrorBody]:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CloseInstancePublicPorts"),
            headers=[
                param[XAmzTargetCloseInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=close_instance_public_ports2_error_mapper,
            request_options=request_options,
        )

    async def copy_snapshot(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CopySnapshotErrorBody]:
        """Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot
        of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic
        snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When
        copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name
        parameters. When copying an automatic snapshot, be sure to define the source region, source resource name,
        target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CopySnapshot"),
            headers=[
                param[XAmzTargetCopySnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_snapshot_error_mapper,
            request_options=request_options,
        )

    async def download_default_key_pair2(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadDefaultKeyPair2ErrorBody]:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DownloadDefaultKeyPair"),
            headers=[
                param[XAmzTargetDownloadDefaultKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=download_default_key_pair2_error_mapper,
            request_options=request_options,
        )

    async def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationErrorBody]:
        """Returns information about a specific operation. Operations include events such as when you create an
        instance, allocate a static IP, attach a static IP, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperation"),
            headers=[
                param[XAmzTargetGetOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_operation_error_mapper,
            request_options=request_options,
        )

    async def get_operations(
        self, x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationsErrorBody]:
        """Returns information about all operations. Results are returned from oldest to newest, up to a maximum of 200.
        Results can be paged by making each subsequent call to GetOperations use the maximum (last) statusChangedAt
        value from the previous request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperations"),
            headers=[
                param[XAmzTargetGetOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_operations_error_mapper,
            request_options=request_options,
        )

    async def get_operations_for_resource(
        self,
        x_amz_target: XAmzTargetGetOperationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOperationsForResourceErrorBody]:
        """Gets operations for a specific resource (an instance or a static IP).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperationsForResource"),
            headers=[
                param[XAmzTargetGetOperationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_operations_for_resource_error_mapper,
            request_options=request_options,
        )

    async def is_vpc_peered2(
        self, x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsVpcPeered2ErrorBody]:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#IsVpcPeered"),
            headers=[
                param[XAmzTargetIsVpcPeeredOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=is_vpc_peered2_error_mapper,
            request_options=request_options,
        )

    async def open_instance_public_ports2(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenInstancePublicPorts2ErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OpenInstancePublicPorts"),
            headers=[
                param[XAmzTargetOpenInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=open_instance_public_ports2_error_mapper,
            request_options=request_options,
        )

    async def peer_vpc2(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PeerVpc2ErrorBody]:
        """Peers the Lightsail VPC with the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PeerVpc"),
            headers=[
                param[XAmzTargetPeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=peer_vpc2_error_mapper,
            request_options=request_options,
        )

    async def reboot_instance2(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootInstance2ErrorBody]:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootInstance"),
            headers=[
                param[XAmzTargetRebootInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_instance2_error_mapper,
            request_options=request_options,
        )

    async def reboot_relational_database(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootRelationalDatabaseErrorBody]:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootRelationalDatabase"),
            headers=[
                param[XAmzTargetRebootRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_relational_database_error_mapper,
            request_options=request_options,
        )

    async def release_static_ip(
        self, x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReleaseStaticIpErrorBody]:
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
            error_mapper=release_static_ip_error_mapper,
            request_options=request_options,
        )

    async def unpeer_vpc2(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnpeerVpc2ErrorBody]:
        """Unpeers the Lightsail VPC from the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnpeerVpc"),
            headers=[
                param[XAmzTargetUnpeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unpeer_vpc2_error_mapper,
            request_options=request_options,
        )
