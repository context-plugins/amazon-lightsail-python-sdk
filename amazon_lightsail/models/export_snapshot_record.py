from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination_info import DestinationInfo, DestinationInfoDict
from .enums.resource_type_export_snapshot_record import ResourceTypeExportSnapshotRecordOrStr
from .enums.state_export_snapshot_record import StateExportSnapshotRecordOrStr
from .export_snapshot_record_source_info import ExportSnapshotRecordSourceInfo, ExportSnapshotRecordSourceInfoDict
from .resource_location import ResourceLocation, ResourceLocationDict


class ExportSnapshotRecord(SdkBaseModel):
    name: Optional[str] = UNSET
    """The export snapshot record name."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the export snapshot record."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the export snapshot record was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeExportSnapshotRecordOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (ExportSnapshotRecord)."""

    state: Optional[StateExportSnapshotRecordOrStr] = UNSET
    """The state of the export snapshot record."""

    source_info: Optional[ExportSnapshotRecordSourceInfo] = Field(default=UNSET, alias="sourceInfo")
    destination_info: Optional[DestinationInfo] = Field(default=UNSET, alias="destinationInfo")


class ExportSnapshotRecordDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeExportSnapshotRecordOrStr]
    state: NotRequired[StateExportSnapshotRecordOrStr]
    source_info: NotRequired[ExportSnapshotRecordSourceInfoDict]
    destination_info: NotRequired[DestinationInfoDict]
