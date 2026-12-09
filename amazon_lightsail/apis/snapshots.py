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
from ..errors.copy_snapshot2_error import CopySnapshot2ErrorBody, copy_snapshot2_error_mapper
from ..errors.create_disk_from_snapshot_error import (
    CreateDiskFromSnapshotErrorBody,
    create_disk_from_snapshot_error_mapper,
)
from ..errors.create_disk_snapshot_error import CreateDiskSnapshotErrorBody, create_disk_snapshot_error_mapper
from ..errors.create_instance_snapshot_error import (
    CreateInstanceSnapshotErrorBody,
    create_instance_snapshot_error_mapper,
)
from ..errors.create_instances_from_snapshot2_error import (
    CreateInstancesFromSnapshot2ErrorBody,
    create_instances_from_snapshot2_error_mapper,
)
from ..errors.delete_auto_snapshot_error import DeleteAutoSnapshotErrorBody, delete_auto_snapshot_error_mapper
from ..errors.delete_disk_snapshot_error import DeleteDiskSnapshotErrorBody, delete_disk_snapshot_error_mapper
from ..errors.delete_instance_snapshot_error import (
    DeleteInstanceSnapshotErrorBody,
    delete_instance_snapshot_error_mapper,
)
from ..errors.export_snapshot_error import ExportSnapshotErrorBody, export_snapshot_error_mapper
from ..errors.get_auto_snapshots_error import GetAutoSnapshotsErrorBody, get_auto_snapshots_error_mapper
from ..errors.get_disk_snapshot_error import GetDiskSnapshotErrorBody, get_disk_snapshot_error_mapper
from ..errors.get_disk_snapshots_error import GetDiskSnapshotsErrorBody, get_disk_snapshots_error_mapper
from ..errors.get_export_snapshot_records_error import (
    GetExportSnapshotRecordsErrorBody,
    get_export_snapshot_records_error_mapper,
)
from ..errors.get_instance_snapshot_error import GetInstanceSnapshotErrorBody, get_instance_snapshot_error_mapper
from ..errors.get_instance_snapshots_error import GetInstanceSnapshotsErrorBody, get_instance_snapshots_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_snapshots_api import XAmzTargetAmazonLightsailSnapshotsApiOrStr
from ..models.enums.x_amz_target_copy_snapshot import XAmzTargetCopySnapshotOrStr
from ..models.enums.x_amz_target_create_disk_from_snapshot import XAmzTargetCreateDiskFromSnapshotOrStr
from ..models.enums.x_amz_target_create_disk_snapshot import XAmzTargetCreateDiskSnapshotOrStr
from ..models.enums.x_amz_target_create_instance_snapshot import XAmzTargetCreateInstanceSnapshotOrStr
from ..models.enums.x_amz_target_create_instances_from_snapshot import XAmzTargetCreateInstancesFromSnapshotOrStr
from ..models.enums.x_amz_target_delete_auto_snapshot import XAmzTargetDeleteAutoSnapshotOrStr
from ..models.enums.x_amz_target_delete_disk_snapshot import XAmzTargetDeleteDiskSnapshotOrStr
from ..models.enums.x_amz_target_delete_instance_snapshot import XAmzTargetDeleteInstanceSnapshotOrStr
from ..models.enums.x_amz_target_get_auto_snapshots import XAmzTargetGetAutoSnapshotsOrStr
from ..models.enums.x_amz_target_get_disk_snapshot import XAmzTargetGetDiskSnapshotOrStr
from ..models.enums.x_amz_target_get_disk_snapshots import XAmzTargetGetDiskSnapshotsOrStr
from ..models.enums.x_amz_target_get_export_snapshot_records import XAmzTargetGetExportSnapshotRecordsOrStr
from ..models.enums.x_amz_target_get_instance_snapshot import XAmzTargetGetInstanceSnapshotOrStr
from ..models.enums.x_amz_target_get_instance_snapshots import XAmzTargetGetInstanceSnapshotsOrStr
from ..server.server import Server


class Snapshots:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SnapshotsWithRawResponse(client, server, auth)

    def copy_snapshot2(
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
        return unwrap(self._with_raw_response.copy_snapshot2(x_amz_target, request_options=request_options))

    def create_disk_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be
        attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk from
        snapshot operation supports tag-based access control via request tags and resource tags applied to the resource
        identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_disk_from_snapshot(x_amz_target, request_options=request_options))

    def create_disk_snapshot(
        self, x_amz_target: XAmzTargetCreateDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and
        to save data before shutting down a Lightsail instance. You can take a snapshot of an attached disk that is in
        use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is
        issued. This may exclude any data that has been cached by any applications or the operating system. If you can
        pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete.
        Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the
        Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and
        complete snapshot. You may remount and use your disk while the snapshot status is pending. You can also use this
        operation to create a snapshot of an instance's system volume. You might want to do this, for example, to
        recover data from the system volume of a botched instance or to create a backup of the system volume like you
        would for a block storage disk. To create a snapshot of a system volume, just define the instance name para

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
        return unwrap(self._with_raw_response.create_disk_snapshot(x_amz_target, request_options=request_options))

    def create_instance_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new
        instance that is based on that snapshot. The create instance snapshot operation supports tag-based access
        control via request tags. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_instance_snapshot(x_amz_target, request_options=request_options))

    def create_instances_from_snapshot2(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.create_instances_from_snapshot2(x_amz_target, request_options=request_options)
        )

    def delete_auto_snapshot(
        self, x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an automatic snapshot of an instance or disk. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_auto_snapshot(x_amz_target, request_options=request_options))

    def delete_disk_snapshot(
        self, x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified disk snapshot. When you make periodic snapshots of a disk, the snapshots are
        incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new
        snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless
        of which prior snapshots have been deleted, all active snapshots will have access to all the information needed
        to restore the disk. The delete disk snapshot operation supports tag-based access control via resource tags
        applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail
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
        return unwrap(self._with_raw_response.delete_disk_snapshot(x_amz_target, request_options=request_options))

    def delete_instance_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific snapshot of a virtual private server (or instance). The delete instance snapshot operation
        supports tag-based access control via resource tags applied to the resource identified by instance snapshot
        name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.delete_instance_snapshot(x_amz_target, request_options=request_options))

    def export_snapshot(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon
        EC2). This operation results in an export snapshot record that can be used with the create cloud formation stack
        operation to create new Amazon EC2 instances. Exported instance snapshots appear in Amazon EC2 as Amazon Machine
        Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume.
        Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon
        Web Services Region in Amazon EC2 as the source Lightsail snapshot. The export snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by source snapshot name. For more
        information, see the Amazon Lightsail Developer Guide. Use the get instance snapshots or get disk snapshots
        operations to get a list of snapshots that you can export to Amazon EC2.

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
        return unwrap(self._with_raw_response.export_snapshot(x_amz_target, request_options=request_options))

    def get_auto_snapshots(
        self, x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the available automatic snapshots for an instance or disk. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_auto_snapshots(x_amz_target, request_options=request_options))

    def get_disk_snapshot(
        self, x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific block storage disk snapshot.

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
        return unwrap(self._with_raw_response.get_disk_snapshot(x_amz_target, request_options=request_options))

    def get_disk_snapshots(
        self, x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all block storage disk snapshots in your AWS account and region.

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
        return unwrap(self._with_raw_response.get_disk_snapshots(x_amz_target, request_options=request_options))

    def get_export_snapshot_records(
        self,
        x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all export snapshot records created as a result of the export snapshot operation. An export snapshot
        record can be used to create a new Amazon EC2 instance and its related resources with the
        CreateCloudFormationStack action.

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
            self._with_raw_response.get_export_snapshot_records(x_amz_target, request_options=request_options)
        )

    def get_instance_snapshot(
        self, x_amz_target: XAmzTargetGetInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific instance snapshot.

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
        return unwrap(self._with_raw_response.get_instance_snapshot(x_amz_target, request_options=request_options))

    def get_instance_snapshots(
        self, x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns all instance snapshots for the user's account.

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
        return unwrap(self._with_raw_response.get_instance_snapshots(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SnapshotsWithRawResponse:
        return self._with_raw_response


class AsyncSnapshots:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSnapshotsWithRawResponse(client, server, auth)

    async def copy_snapshot2(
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
        return unwrap(await self._with_raw_response.copy_snapshot2(x_amz_target, request_options=request_options))

    async def create_disk_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be
        attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk from
        snapshot operation supports tag-based access control via request tags and resource tags applied to the resource
        identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_disk_from_snapshot(x_amz_target, request_options=request_options)
        )

    async def create_disk_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and
        to save data before shutting down a Lightsail instance. You can take a snapshot of an attached disk that is in
        use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is
        issued. This may exclude any data that has been cached by any applications or the operating system. If you can
        pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete.
        Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the
        Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and
        complete snapshot. You may remount and use your disk while the snapshot status is pending. You can also use this
        operation to create a snapshot of an instance's system volume. You might want to do this, for example, to
        recover data from the system volume of a botched instance or to create a backup of the system volume like you
        would for a block storage disk. To create a snapshot of a system volume, just define the instance name para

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
        return unwrap(await self._with_raw_response.create_disk_snapshot(x_amz_target, request_options=request_options))

    async def create_instance_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new
        instance that is based on that snapshot. The create instance snapshot operation supports tag-based access
        control via request tags. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_instance_snapshot(x_amz_target, request_options=request_options)
        )

    async def create_instances_from_snapshot2(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_instances_from_snapshot2(x_amz_target, request_options=request_options)
        )

    async def delete_auto_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an automatic snapshot of an instance or disk. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_auto_snapshot(x_amz_target, request_options=request_options))

    async def delete_disk_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified disk snapshot. When you make periodic snapshots of a disk, the snapshots are
        incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new
        snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless
        of which prior snapshots have been deleted, all active snapshots will have access to all the information needed
        to restore the disk. The delete disk snapshot operation supports tag-based access control via resource tags
        applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail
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
        return unwrap(await self._with_raw_response.delete_disk_snapshot(x_amz_target, request_options=request_options))

    async def delete_instance_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific snapshot of a virtual private server (or instance). The delete instance snapshot operation
        supports tag-based access control via resource tags applied to the resource identified by instance snapshot
        name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.delete_instance_snapshot(x_amz_target, request_options=request_options)
        )

    async def export_snapshot(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon
        EC2). This operation results in an export snapshot record that can be used with the create cloud formation stack
        operation to create new Amazon EC2 instances. Exported instance snapshots appear in Amazon EC2 as Amazon Machine
        Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume.
        Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon
        Web Services Region in Amazon EC2 as the source Lightsail snapshot. The export snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by source snapshot name. For more
        information, see the Amazon Lightsail Developer Guide. Use the get instance snapshots or get disk snapshots
        operations to get a list of snapshots that you can export to Amazon EC2.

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
        return unwrap(await self._with_raw_response.export_snapshot(x_amz_target, request_options=request_options))

    async def get_auto_snapshots(
        self, x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the available automatic snapshots for an instance or disk. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_auto_snapshots(x_amz_target, request_options=request_options))

    async def get_disk_snapshot(
        self, x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific block storage disk snapshot.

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
        return unwrap(await self._with_raw_response.get_disk_snapshot(x_amz_target, request_options=request_options))

    async def get_disk_snapshots(
        self, x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all block storage disk snapshots in your AWS account and region.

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
        return unwrap(await self._with_raw_response.get_disk_snapshots(x_amz_target, request_options=request_options))

    async def get_export_snapshot_records(
        self,
        x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all export snapshot records created as a result of the export snapshot operation. An export snapshot
        record can be used to create a new Amazon EC2 instance and its related resources with the
        CreateCloudFormationStack action.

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
            await self._with_raw_response.get_export_snapshot_records(x_amz_target, request_options=request_options)
        )

    async def get_instance_snapshot(
        self,
        x_amz_target: XAmzTargetGetInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific instance snapshot.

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
            await self._with_raw_response.get_instance_snapshot(x_amz_target, request_options=request_options)
        )

    async def get_instance_snapshots(
        self,
        x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all instance snapshots for the user's account.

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
            await self._with_raw_response.get_instance_snapshots(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSnapshotsWithRawResponse:
        return self._with_raw_response


class SnapshotsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def copy_snapshot2(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CopySnapshot2ErrorBody]:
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
            error_mapper=copy_snapshot2_error_mapper,
            request_options=request_options,
        )

    def create_disk_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDiskFromSnapshotErrorBody]:
        """Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be
        attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk from
        snapshot operation supports tag-based access control via request tags and resource tags applied to the resource
        identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDiskFromSnapshot"),
            headers=[
                param[XAmzTargetCreateDiskFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_disk_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def create_disk_snapshot(
        self, x_amz_target: XAmzTargetCreateDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDiskSnapshotErrorBody]:
        """Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and
        to save data before shutting down a Lightsail instance. You can take a snapshot of an attached disk that is in
        use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is
        issued. This may exclude any data that has been cached by any applications or the operating system. If you can
        pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete.
        Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the
        Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and
        complete snapshot. You may remount and use your disk while the snapshot status is pending. You can also use this
        operation to create a snapshot of an instance's system volume. You might want to do this, for example, to
        recover data from the system volume of a botched instance or to create a backup of the system volume like you
        would for a block storage disk. To create a snapshot of a system volume, just define the instance name para

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDiskSnapshot"),
            headers=[
                param[XAmzTargetCreateDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    def create_instance_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceSnapshotErrorBody]:
        """Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new
        instance that is based on that snapshot. The create instance snapshot operation supports tag-based access
        control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceSnapshot"),
            headers=[
                param[XAmzTargetCreateInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    def create_instances_from_snapshot2(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstancesFromSnapshot2ErrorBody]:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstancesFromSnapshot"),
            headers=[
                param[XAmzTargetCreateInstancesFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instances_from_snapshot2_error_mapper,
            request_options=request_options,
        )

    def delete_auto_snapshot(
        self, x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAutoSnapshotErrorBody]:
        """Deletes an automatic snapshot of an instance or disk. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAutoSnapshot"),
            headers=[
                param[XAmzTargetDeleteAutoSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_auto_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_disk_snapshot(
        self, x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDiskSnapshotErrorBody]:
        """Deletes the specified disk snapshot. When you make periodic snapshots of a disk, the snapshots are
        incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new
        snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless
        of which prior snapshots have been deleted, all active snapshots will have access to all the information needed
        to restore the disk. The delete disk snapshot operation supports tag-based access control via resource tags
        applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDiskSnapshot"),
            headers=[
                param[XAmzTargetDeleteDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_instance_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceSnapshotErrorBody]:
        """Deletes a specific snapshot of a virtual private server (or instance). The delete instance snapshot operation
        supports tag-based access control via resource tags applied to the resource identified by instance snapshot
        name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceSnapshot"),
            headers=[
                param[XAmzTargetDeleteInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    def export_snapshot(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportSnapshotErrorBody]:
        """Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon
        EC2). This operation results in an export snapshot record that can be used with the create cloud formation stack
        operation to create new Amazon EC2 instances. Exported instance snapshots appear in Amazon EC2 as Amazon Machine
        Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume.
        Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon
        Web Services Region in Amazon EC2 as the source Lightsail snapshot. The export snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by source snapshot name. For more
        information, see the Amazon Lightsail Developer Guide. Use the get instance snapshots or get disk snapshots
        operations to get a list of snapshots that you can export to Amazon EC2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportSnapshot"),
            headers=[
                param[XAmzTargetAmazonLightsailSnapshotsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_auto_snapshots(
        self, x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAutoSnapshotsErrorBody]:
        """Returns the available automatic snapshots for an instance or disk. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutoSnapshots"),
            headers=[
                param[XAmzTargetGetAutoSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_auto_snapshots_error_mapper,
            request_options=request_options,
        )

    def get_disk_snapshot(
        self, x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskSnapshotErrorBody]:
        """Returns information about a specific block storage disk snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiskSnapshot"),
            headers=[
                param[XAmzTargetGetDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_disk_snapshots(
        self, x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskSnapshotsErrorBody]:
        """Returns information about all block storage disk snapshots in your AWS account and region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiskSnapshots"),
            headers=[
                param[XAmzTargetGetDiskSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_disk_snapshots_error_mapper,
            request_options=request_options,
        )

    def get_export_snapshot_records(
        self,
        x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetExportSnapshotRecordsErrorBody]:
        """Returns all export snapshot records created as a result of the export snapshot operation. An export snapshot
        record can be used to create a new Amazon EC2 instance and its related resources with the
        CreateCloudFormationStack action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetExportSnapshotRecords"),
            headers=[
                param[XAmzTargetGetExportSnapshotRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_export_snapshot_records_error_mapper,
            request_options=request_options,
        )

    def get_instance_snapshot(
        self, x_amz_target: XAmzTargetGetInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceSnapshotErrorBody]:
        """Returns information about a specific instance snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceSnapshot"),
            headers=[
                param[XAmzTargetGetInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_instance_snapshots(
        self, x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceSnapshotsErrorBody]:
        """Returns all instance snapshots for the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceSnapshots"),
            headers=[
                param[XAmzTargetGetInstanceSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_snapshots_error_mapper,
            request_options=request_options,
        )


class AsyncSnapshotsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def copy_snapshot2(
        self, x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CopySnapshot2ErrorBody]:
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
            error_mapper=copy_snapshot2_error_mapper,
            request_options=request_options,
        )

    async def create_disk_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDiskFromSnapshotErrorBody]:
        """Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be
        attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk from
        snapshot operation supports tag-based access control via request tags and resource tags applied to the resource
        identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDiskFromSnapshot"),
            headers=[
                param[XAmzTargetCreateDiskFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_disk_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def create_disk_snapshot(
        self,
        x_amz_target: XAmzTargetCreateDiskSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDiskSnapshotErrorBody]:
        """Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and
        to save data before shutting down a Lightsail instance. You can take a snapshot of an attached disk that is in
        use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is
        issued. This may exclude any data that has been cached by any applications or the operating system. If you can
        pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete.
        Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the
        Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and
        complete snapshot. You may remount and use your disk while the snapshot status is pending. You can also use this
        operation to create a snapshot of an instance's system volume. You might want to do this, for example, to
        recover data from the system volume of a botched instance or to create a backup of the system volume like you
        would for a block storage disk. To create a snapshot of a system volume, just define the instance name para

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDiskSnapshot"),
            headers=[
                param[XAmzTargetCreateDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    async def create_instance_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceSnapshotErrorBody]:
        """Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new
        instance that is based on that snapshot. The create instance snapshot operation supports tag-based access
        control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceSnapshot"),
            headers=[
                param[XAmzTargetCreateInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    async def create_instances_from_snapshot2(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstancesFromSnapshot2ErrorBody]:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstancesFromSnapshot"),
            headers=[
                param[XAmzTargetCreateInstancesFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instances_from_snapshot2_error_mapper,
            request_options=request_options,
        )

    async def delete_auto_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAutoSnapshotErrorBody]:
        """Deletes an automatic snapshot of an instance or disk. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAutoSnapshot"),
            headers=[
                param[XAmzTargetDeleteAutoSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_auto_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_disk_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDiskSnapshotErrorBody]:
        """Deletes the specified disk snapshot. When you make periodic snapshots of a disk, the snapshots are
        incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new
        snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless
        of which prior snapshots have been deleted, all active snapshots will have access to all the information needed
        to restore the disk. The delete disk snapshot operation supports tag-based access control via resource tags
        applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDiskSnapshot"),
            headers=[
                param[XAmzTargetDeleteDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceSnapshotErrorBody]:
        """Deletes a specific snapshot of a virtual private server (or instance). The delete instance snapshot operation
        supports tag-based access control via resource tags applied to the resource identified by instance snapshot
        name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceSnapshot"),
            headers=[
                param[XAmzTargetDeleteInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    async def export_snapshot(
        self,
        x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportSnapshotErrorBody]:
        """Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon
        EC2). This operation results in an export snapshot record that can be used with the create cloud formation stack
        operation to create new Amazon EC2 instances. Exported instance snapshots appear in Amazon EC2 as Amazon Machine
        Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume.
        Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon
        Web Services Region in Amazon EC2 as the source Lightsail snapshot. The export snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by source snapshot name. For more
        information, see the Amazon Lightsail Developer Guide. Use the get instance snapshots or get disk snapshots
        operations to get a list of snapshots that you can export to Amazon EC2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportSnapshot"),
            headers=[
                param[XAmzTargetAmazonLightsailSnapshotsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_auto_snapshots(
        self, x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAutoSnapshotsErrorBody]:
        """Returns the available automatic snapshots for an instance or disk. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutoSnapshots"),
            headers=[
                param[XAmzTargetGetAutoSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_auto_snapshots_error_mapper,
            request_options=request_options,
        )

    async def get_disk_snapshot(
        self, x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskSnapshotErrorBody]:
        """Returns information about a specific block storage disk snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiskSnapshot"),
            headers=[
                param[XAmzTargetGetDiskSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_disk_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_disk_snapshots(
        self, x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDiskSnapshotsErrorBody]:
        """Returns information about all block storage disk snapshots in your AWS account and region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiskSnapshots"),
            headers=[
                param[XAmzTargetGetDiskSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_disk_snapshots_error_mapper,
            request_options=request_options,
        )

    async def get_export_snapshot_records(
        self,
        x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetExportSnapshotRecordsErrorBody]:
        """Returns all export snapshot records created as a result of the export snapshot operation. An export snapshot
        record can be used to create a new Amazon EC2 instance and its related resources with the
        CreateCloudFormationStack action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetExportSnapshotRecords"),
            headers=[
                param[XAmzTargetGetExportSnapshotRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_export_snapshot_records_error_mapper,
            request_options=request_options,
        )

    async def get_instance_snapshot(
        self,
        x_amz_target: XAmzTargetGetInstanceSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceSnapshotErrorBody]:
        """Returns information about a specific instance snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceSnapshot"),
            headers=[
                param[XAmzTargetGetInstanceSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_instance_snapshots(
        self,
        x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceSnapshotsErrorBody]:
        """Returns all instance snapshots for the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceSnapshots"),
            headers=[
                param[XAmzTargetGetInstanceSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_snapshots_error_mapper,
            request_options=request_options,
        )
