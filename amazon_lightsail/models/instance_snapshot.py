from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .disk import Disk, DiskDict
from .enums.resource_type_instance_snapshot import ResourceTypeInstanceSnapshotOrStr
from .enums.state_instance_snapshot import StateInstanceSnapshotOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class InstanceSnapshot(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the snapshot."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the snapshot
    (arn:aws:lightsail:us-east-2:123456789101:InstanceSnapshot/d23b5706-3322-4d83-81e5-12345EXAMPLE)."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the snapshot was created (1479907467.024)."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeInstanceSnapshotOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource (usually InstanceSnapshot)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    state: Optional[StateInstanceSnapshotOrStr] = UNSET
    """The state the snapshot is in."""

    progress: Optional[str] = UNSET
    """The progress of the snapshot. This is populated only for disk snapshots, and is null for instance snapshots."""

    from_attached_disks: Optional[list[Disk]] = Field(default=UNSET, alias="fromAttachedDisks")
    """An array of disk objects containing information about all block storage disks."""

    from_instance_name: Optional[str] = Field(default=UNSET, alias="fromInstanceName")
    """The instance from which the snapshot was created."""

    from_instance_arn: Optional[str] = Field(default=UNSET, alias="fromInstanceArn")
    """The Amazon Resource Name (ARN) of the instance from which the snapshot was created
    (arn:aws:lightsail:us-east-2:123456789101:Instance/64b8404c-ccb1-430b-8daf-12345EXAMPLE)."""

    from_blueprint_id: Optional[str] = Field(default=UNSET, alias="fromBlueprintId")
    """The blueprint ID from which you created the snapshot (amazon_linux_2023). A blueprint is a virtual private server
    (or instance) image used to create instances quickly."""

    from_bundle_id: Optional[str] = Field(default=UNSET, alias="fromBundleId")
    """The bundle ID from which you created the snapshot (micro_x_x)."""

    is_from_auto_snapshot: Optional[bool] = Field(default=UNSET, alias="isFromAutoSnapshot")
    """A Boolean value indicating whether the snapshot was created from an automatic snapshot."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size in GB of the SSD."""


class InstanceSnapshotDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeInstanceSnapshotOrStr]
    tags: NotRequired[list[TagModelDict]]
    state: NotRequired[StateInstanceSnapshotOrStr]
    progress: NotRequired[str]
    from_attached_disks: NotRequired[list[DiskDict]]
    from_instance_name: NotRequired[str]
    from_instance_arn: NotRequired[str]
    from_blueprint_id: NotRequired[str]
    from_bundle_id: NotRequired[str]
    is_from_auto_snapshot: NotRequired[bool]
    size_in_gb: NotRequired[int]
