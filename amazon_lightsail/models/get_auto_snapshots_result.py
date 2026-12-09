from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_snapshot_details import AutoSnapshotDetails, AutoSnapshotDetailsDict
from .enums.resource_type_get_auto_snapshots_result import ResourceTypeGetAutoSnapshotsResultOrStr


class GetAutoSnapshotsResult(SdkBaseModel):
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The name of the source instance or disk for the automatic snapshots."""

    resource_type: Optional[ResourceTypeGetAutoSnapshotsResultOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type of the automatic snapshot. The possible values are Instance, and Disk."""

    auto_snapshots: Optional[list[AutoSnapshotDetails]] = Field(default=UNSET, alias="autoSnapshots")
    """An array of objects that describe the automatic snapshots that are available for the specified source instance or
    disk."""


class GetAutoSnapshotsResultDict(TypedDict):
    resource_name: NotRequired[str]
    resource_type: NotRequired[ResourceTypeGetAutoSnapshotsResultOrStr]
    auto_snapshots: NotRequired[list[AutoSnapshotDetailsDict]]
