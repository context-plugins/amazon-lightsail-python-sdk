from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_region import SourceRegionOrStr


class CopySnapshotRequest(SdkBaseModel):
    source_snapshot_name: Optional[str] = Field(default=UNSET, alias="sourceSnapshotName")
    """The name of the source manual snapshot to copy. Constraint: Define this parameter only when copying a manual
    snapshot as another manual snapshot."""

    source_resource_name: Optional[str] = Field(default=UNSET, alias="sourceResourceName")
    """The name of the source instance or disk from which the source automatic snapshot was created. Constraint: Define
    this parameter only when copying an automatic snapshot as a manual snapshot. For more information, see the Amazon
    Lightsail Developer Guide."""

    restore_date: Optional[str] = Field(default=UNSET, alias="restoreDate")
    """The date of the source automatic snapshot to copy. Use the get auto snapshots operation to identify the dates of
    the available automatic snapshots. Constraints: Must be specified in YYYY-MM-DD format. This parameter cannot be
    defined together with the use latest restorable auto snapshot parameter. The restore date and use latest restorable
    auto snapshot parameters are mutually exclusive. Define this parameter only when copying an automatic snapshot as a
    manual snapshot. For more information, see the Amazon Lightsail Developer Guide."""

    use_latest_restorable_auto_snapshot: Optional[bool] = Field(default=UNSET, alias="useLatestRestorableAutoSnapshot")
    """A Boolean value to indicate whether to use the latest available automatic snapshot of the specified source
    instance or disk. Constraints: This parameter cannot be defined together with the restore date parameter. The use
    latest restorable auto snapshot and restore date parameters are mutually exclusive. Define this parameter only when
    copying an automatic snapshot as a manual snapshot. For more information, see the Amazon Lightsail Developer
    Guide."""

    target_snapshot_name: str = Field(alias="targetSnapshotName")
    """The name of the new manual snapshot to be created as a copy."""

    source_region: SourceRegionOrStr = Field(alias="sourceRegion")
    """The Amazon Web Services Region where the source manual or automatic snapshot is located."""


class CopySnapshotRequestDict(TypedDict):
    source_snapshot_name: NotRequired[str]
    source_resource_name: NotRequired[str]
    restore_date: NotRequired[str]
    use_latest_restorable_auto_snapshot: NotRequired[bool]
    target_snapshot_name: str
    source_region: SourceRegionOrStr
