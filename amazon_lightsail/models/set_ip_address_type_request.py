from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type import IpAddressTypeOrStr
from .enums.resource_type_set_ip_address_type_request import ResourceTypeSetIpAddressTypeRequestOrStr


class SetIpAddressTypeRequest(SdkBaseModel):
    resource_type: ResourceTypeSetIpAddressTypeRequestOrStr = Field(alias="resourceType")
    """The resource type. The resource values are Distribution, Instance, and LoadBalancer. Distribution-related APIs
    are available only in the N. Virginia (us-east-1) Amazon Web Services Region. Set your Amazon Web Services Region
    configuration to us-east-1 to create, view, or edit distributions."""

    resource_name: str = Field(alias="resourceName")
    """The name of the resource for which to set the IP address type."""

    ip_address_type: IpAddressTypeOrStr = Field(alias="ipAddressType")
    """The IP address type to set for the specified resource. The possible values are ipv4 for IPv4 only, ipv6 for IPv6
    only, and dualstack for IPv4 and IPv6."""

    accept_bundle_update: Optional[bool] = Field(default=UNSET, alias="acceptBundleUpdate")
    """Required parameter to accept the instance bundle update when changing to, and from, IPv6-only. An instance bundle
    will change when switching from dual-stack or ipv4, to ipv6. It also changes when switching from ipv6, to dual-stack
    or ipv4. You must include this parameter in the command to update the bundle. For example, if you switch from
    dual-stack to ipv6, the bundle will be updated, and billing for the IPv6-only instance bundle begins immediately."""


class SetIpAddressTypeRequestDict(TypedDict):
    resource_type: ResourceTypeSetIpAddressTypeRequestOrStr
    resource_name: str
    ip_address_type: IpAddressTypeOrStr
    accept_bundle_update: NotRequired[bool]
