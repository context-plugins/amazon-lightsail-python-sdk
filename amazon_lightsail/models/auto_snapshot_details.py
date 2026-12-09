from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_disk import AttachedDisk, AttachedDiskDict
from .enums.status_amazon_lightsail_snapshots_api import StatusAmazonLightsailSnapshotsApiOrStr


class AutoSnapshotDetails(SdkBaseModel):
    date: Optional[str] = UNSET
    """The date of the automatic snapshot in YYYY-MM-DD format."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the automatic snapshot was created."""

    status: Optional[StatusAmazonLightsailSnapshotsApiOrStr] = UNSET
    """The status of the automatic snapshot."""

    from_attached_disks: Optional[list[AttachedDisk]] = Field(default=UNSET, alias="fromAttachedDisks")
    """An array of objects that describe the block storage disks attached to the instance when the automatic snapshot
    was created."""


class AutoSnapshotDetailsDict(TypedDict):
    date: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonLightsailSnapshotsApiOrStr]
    from_attached_disks: NotRequired[list[AttachedDiskDict]]
