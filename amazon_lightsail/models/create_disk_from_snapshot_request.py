from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_on_request import AddOnRequest, AddOnRequestDict
from .tag_model import TagModel, TagModelDict


class CreateDiskFromSnapshotRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The unique Lightsail disk name (my-disk)."""

    disk_snapshot_name: Optional[str] = Field(default=UNSET, alias="diskSnapshotName")
    """The name of the disk snapshot (my-snapshot) from which to create the new storage disk. Constraint: This parameter
    cannot be defined together with the source disk name parameter. The disk snapshot name and source disk name
    parameters are mutually exclusive."""

    availability_zone: str = Field(alias="availabilityZone")
    """The Availability Zone where you want to create the disk (us-east-2a). Choose the same Availability Zone as the
    Lightsail instance where you want to create the disk. Use the GetRegions operation to list the Availability Zones
    where Lightsail is currently available."""

    size_in_gb: int = Field(alias="sizeInGb")
    """The size of the disk in GB (32)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""

    add_ons: Optional[list[AddOnRequest]] = Field(default=UNSET, alias="addOns")
    """An array of objects that represent the add-ons to enable for the new disk."""

    source_disk_name: Optional[str] = Field(default=UNSET, alias="sourceDiskName")
    """The name of the source disk from which the source automatic snapshot was created. Constraints: This parameter
    cannot be defined together with the disk snapshot name parameter. The source disk name and disk snapshot name
    parameters are mutually exclusive. Define this parameter only when creating a new disk from an automatic snapshot.
    For more information, see the Amazon Lightsail Developer Guide."""

    restore_date: Optional[str] = Field(default=UNSET, alias="restoreDate")
    """The date of the automatic snapshot to use for the new disk. Use the get auto snapshots operation to identify the
    dates of the available automatic snapshots. Constraints: Must be specified in YYYY-MM-DD format. This parameter
    cannot be defined together with the use latest restorable auto snapshot parameter. The restore date and use latest
    restorable auto snapshot parameters are mutually exclusive. Define this parameter only when creating a new disk from
    an automatic snapshot. For more information, see the Amazon Lightsail Developer Guide."""

    use_latest_restorable_auto_snapshot: Optional[bool] = Field(default=UNSET, alias="useLatestRestorableAutoSnapshot")
    """A Boolean value to indicate whether to use the latest available automatic snapshot. Constraints: This parameter
    cannot be defined together with the restore date parameter. The use latest restorable auto snapshot and restore date
    parameters are mutually exclusive. Define this parameter only when creating a new disk from an automatic snapshot.
    For more information, see the Amazon Lightsail Developer Guide."""


class CreateDiskFromSnapshotRequestDict(TypedDict):
    disk_name: str
    disk_snapshot_name: NotRequired[str]
    availability_zone: str
    size_in_gb: int
    tags: NotRequired[list[TagModelDict]]
    add_ons: NotRequired[list[AddOnRequestDict]]
    source_disk_name: NotRequired[str]
    restore_date: NotRequired[str]
    use_latest_restorable_auto_snapshot: NotRequired[bool]
