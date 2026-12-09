from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_disk_snapshot import ResourceTypeDiskSnapshotOrStr
from .enums.state_disk_snapshot import StateDiskSnapshotOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class DiskSnapshot(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the disk snapshot (my-disk-snapshot)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the disk snapshot."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the disk snapshot was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeDiskSnapshotOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (DiskSnapshot)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB."""

    state: Optional[StateDiskSnapshotOrStr] = UNSET
    """The status of the disk snapshot operation."""

    progress: Optional[str] = UNSET
    """The progress of the snapshot."""

    from_disk_name: Optional[str] = Field(default=UNSET, alias="fromDiskName")
    """The unique name of the source disk from which the disk snapshot was created."""

    from_disk_arn: Optional[str] = Field(default=UNSET, alias="fromDiskArn")
    """The Amazon Resource Name (ARN) of the source disk from which the disk snapshot was created."""

    from_instance_name: Optional[str] = Field(default=UNSET, alias="fromInstanceName")
    """The unique name of the source instance from which the disk (system volume) snapshot was created."""

    from_instance_arn: Optional[str] = Field(default=UNSET, alias="fromInstanceArn")
    """The Amazon Resource Name (ARN) of the source instance from which the disk (system volume) snapshot was
    created."""

    is_from_auto_snapshot: Optional[bool] = Field(default=UNSET, alias="isFromAutoSnapshot")
    """A Boolean value indicating whether the snapshot was created from an automatic snapshot."""


class DiskSnapshotDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeDiskSnapshotOrStr]
    tags: NotRequired[list[TagModelDict]]
    size_in_gb: NotRequired[int]
    state: NotRequired[StateDiskSnapshotOrStr]
    progress: NotRequired[str]
    from_disk_name: NotRequired[str]
    from_disk_arn: NotRequired[str]
    from_instance_name: NotRequired[str]
    from_instance_arn: NotRequired[str]
    is_from_auto_snapshot: NotRequired[bool]
