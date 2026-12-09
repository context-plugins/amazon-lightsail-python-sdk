from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_cloud_formation_stack_record_source_info import (
    ResourceTypeCloudFormationStackRecordSourceInfoOrStr,
)


class CloudFormationStackRecordSourceInfo(SdkBaseModel):
    resource_type: Optional[ResourceTypeCloudFormationStackRecordSourceInfoOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The Lightsail resource type (ExportSnapshotRecord)."""

    name: Optional[str] = UNSET
    """The name of the record."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the export snapshot record."""


class CloudFormationStackRecordSourceInfoDict(TypedDict):
    resource_type: NotRequired[ResourceTypeCloudFormationStackRecordSourceInfoOrStr]
    name: NotRequired[str]
    arn: NotRequired[str]
