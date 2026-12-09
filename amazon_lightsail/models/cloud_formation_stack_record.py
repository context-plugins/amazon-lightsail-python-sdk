from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cloud_formation_stack_record_source_info import (
    CloudFormationStackRecordSourceInfo,
    CloudFormationStackRecordSourceInfoDict,
)
from .destination_info import DestinationInfo, DestinationInfoDict
from .enums.resource_type import ResourceTypeOrStr
from .enums.state import StateOrStr
from .resource_location import ResourceLocation, ResourceLocationDict


class CloudFormationStackRecord(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the CloudFormation stack record. It starts with CloudFormationStackRecord followed by a GUID."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the CloudFormation stack record."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the CloudFormation stack record was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (CloudFormationStackRecord)."""

    state: Optional[StateOrStr] = UNSET
    """The current state of the CloudFormation stack record."""

    source_info: Optional[list[CloudFormationStackRecordSourceInfo]] = Field(default=UNSET, alias="sourceInfo")
    """A list of objects describing the source of the CloudFormation stack record."""

    destination_info: Optional[DestinationInfo] = Field(default=UNSET, alias="destinationInfo")


class CloudFormationStackRecordDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeOrStr]
    state: NotRequired[StateOrStr]
    source_info: NotRequired[list[CloudFormationStackRecordSourceInfoDict]]
    destination_info: NotRequired[DestinationInfoDict]
