from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_static_ip import ResourceTypeStaticIpOrStr
from .resource_location import ResourceLocation, ResourceLocationDict


class StaticIp(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the static IP (StaticIP-Ohio-EXAMPLE)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the static IP
    (arn:aws:lightsail:us-east-2:123456789101:StaticIp/9cbb4a9e-f8e3-4dfe-b57e-12345EXAMPLE)."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the static IP was created (1479735304.222)."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeStaticIpOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type (usually StaticIp)."""

    ip_address: Optional[str] = Field(default=UNSET, alias="ipAddress")
    """The static IP address."""

    attached_to: Optional[str] = Field(default=UNSET, alias="attachedTo")
    """The instance where the static IP is attached (Amazon_Linux-1GB-Ohio-1)."""

    is_attached: Optional[bool] = Field(default=UNSET, alias="isAttached")
    """A Boolean value indicating whether the static IP is attached."""


class StaticIpDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeStaticIpOrStr]
    ip_address: NotRequired[str]
    attached_to: NotRequired[str]
    is_attached: NotRequired[bool]
