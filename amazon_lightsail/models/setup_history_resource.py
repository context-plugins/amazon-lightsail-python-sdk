from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_amazon_lightsail_setup_api import ResourceTypeAmazonLightsailSetupApiOrStr
from .resource_location import ResourceLocation, ResourceLocationDict


class SetupHistoryResource(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Lightsail resource."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the Lightsail resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp for when the resource was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeAmazonLightsailSetupApiOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type. For example, Instance."""


class SetupHistoryResourceDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeAmazonLightsailSetupApiOrStr]
