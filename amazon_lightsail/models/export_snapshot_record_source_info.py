from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .disk_snapshot_info import DiskSnapshotInfo, DiskSnapshotInfoDict
from .enums.resource_type_export_snapshot_record_source_info import ResourceTypeExportSnapshotRecordSourceInfoOrStr
from .instance_snapshot_info import InstanceSnapshotInfo, InstanceSnapshotInfoDict


class ExportSnapshotRecordSourceInfo(SdkBaseModel):
    resource_type: Optional[ResourceTypeExportSnapshotRecordSourceInfoOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The Lightsail resource type (InstanceSnapshot or DiskSnapshot)."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the source instance or disk snapshot was created."""

    name: Optional[str] = UNSET
    """The name of the source instance or disk snapshot."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the source instance or disk snapshot."""

    from_resource_name: Optional[str] = Field(default=UNSET, alias="fromResourceName")
    """The name of the snapshot's source instance or disk."""

    from_resource_arn: Optional[str] = Field(default=UNSET, alias="fromResourceArn")
    """The Amazon Resource Name (ARN) of the snapshot's source instance or disk."""

    instance_snapshot_info: Optional[InstanceSnapshotInfo] = Field(default=UNSET, alias="instanceSnapshotInfo")
    disk_snapshot_info: Optional[DiskSnapshotInfo] = Field(default=UNSET, alias="diskSnapshotInfo")


class ExportSnapshotRecordSourceInfoDict(TypedDict):
    resource_type: NotRequired[ResourceTypeExportSnapshotRecordSourceInfoOrStr]
    created_at: NotRequired[RFC3339DateTime]
    name: NotRequired[str]
    arn: NotRequired[str]
    from_resource_name: NotRequired[str]
    from_resource_arn: NotRequired[str]
    instance_snapshot_info: NotRequired[InstanceSnapshotInfoDict]
    disk_snapshot_info: NotRequired[DiskSnapshotInfoDict]
