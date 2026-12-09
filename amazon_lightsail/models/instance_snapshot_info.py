from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_info import DiskInfo, DiskInfoDict


class InstanceSnapshotInfo(SdkBaseModel):
    from_bundle_id: Optional[str] = Field(default=UNSET, alias="fromBundleId")
    """The bundle ID from which the source instance was created (micro_x_x)."""

    from_blueprint_id: Optional[str] = Field(default=UNSET, alias="fromBlueprintId")
    """The blueprint ID from which the source instance (amazon_linux_2023)."""

    from_disk_info: Optional[list[DiskInfo]] = Field(default=UNSET, alias="fromDiskInfo")
    """A list of objects describing the disks that were attached to the source instance."""


class InstanceSnapshotInfoDict(TypedDict):
    from_bundle_id: NotRequired[str]
    from_blueprint_id: NotRequired[str]
    from_disk_info: NotRequired[list[DiskInfoDict]]
