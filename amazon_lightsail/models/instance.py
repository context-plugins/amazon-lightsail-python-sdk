from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .add_on import AddOn, AddOnDict
from .enums.ip_address_type_instance import IpAddressTypeInstanceOrStr
from .enums.resource_type_instance import ResourceTypeInstanceOrStr
from .instance_hardware import InstanceHardware, InstanceHardwareDict
from .instance_health_status import InstanceHealthStatus, InstanceHealthStatusDict
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .instance_networking import InstanceNetworking, InstanceNetworkingDict
from .instance_state import InstanceState, InstanceStateDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class Instance(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name the user gave the instance (Amazon_Linux_2023-1)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the instance
    (arn:aws:lightsail:us-east-2:123456789101:Instance/244ad76f-8aad-4741-809f-12345EXAMPLE)."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the instance was created (1479734909.17) in Unix time format."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeInstanceOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource (usually Instance)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    blueprint_id: Optional[str] = Field(default=UNSET, alias="blueprintId")
    """The blueprint ID (amazon_linux_2023)."""

    blueprint_name: Optional[str] = Field(default=UNSET, alias="blueprintName")
    """The friendly name of the blueprint (Amazon Linux 2023)."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The bundle for the instance (micro_x_x)."""

    add_ons: Optional[list[AddOn]] = Field(default=UNSET, alias="addOns")
    """An array of objects representing the add-ons enabled on the instance."""

    is_static_ip: Optional[bool] = Field(default=UNSET, alias="isStaticIp")
    """A Boolean value indicating whether this instance has a static IP assigned to it."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="privateIpAddress")
    """The private IP address of the instance."""

    public_ip_address: Optional[str] = Field(default=UNSET, alias="publicIpAddress")
    """The public IP address of the instance."""

    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipv6Addresses")
    """The IPv6 addresses of the instance."""

    ip_address_type: Optional[IpAddressTypeInstanceOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address type of the instance. The possible values are ipv4 for IPv4 only, ipv6 for IPv6 only, and
    dualstack for IPv4 and IPv6."""

    hardware: Optional[InstanceHardware] = UNSET
    networking: Optional[InstanceNetworking] = UNSET
    state: Optional[InstanceState] = UNSET
    username: Optional[str] = UNSET
    """The user name for connecting to the instance (ec2-user)."""

    ssh_key_name: Optional[str] = Field(default=UNSET, alias="sshKeyName")
    """The name of the SSH key being used to connect to the instance (LightsailDefaultKeyPair)."""

    metadata_options: Optional[InstanceMetadataOptions] = Field(default=UNSET, alias="metadataOptions")
    instance_status: Optional[InstanceHealthStatus] = Field(default=UNSET, alias="instanceStatus")
    system_status: Optional[InstanceHealthStatus] = Field(default=UNSET, alias="systemStatus")


class InstanceDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeInstanceOrStr]
    tags: NotRequired[list[TagModelDict]]
    blueprint_id: NotRequired[str]
    blueprint_name: NotRequired[str]
    bundle_id: NotRequired[str]
    add_ons: NotRequired[list[AddOnDict]]
    is_static_ip: NotRequired[bool]
    private_ip_address: NotRequired[str]
    public_ip_address: NotRequired[str]
    ipv6_addresses: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeInstanceOrStr]
    hardware: NotRequired[InstanceHardwareDict]
    networking: NotRequired[InstanceNetworkingDict]
    state: NotRequired[InstanceStateDict]
    username: NotRequired[str]
    ssh_key_name: NotRequired[str]
    metadata_options: NotRequired[InstanceMetadataOptionsDict]
    instance_status: NotRequired[InstanceHealthStatusDict]
    system_status: NotRequired[InstanceHealthStatusDict]
