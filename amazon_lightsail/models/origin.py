from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_amazon_lightsail_distributions_api import IpAddressTypeAmazonLightsailDistributionsApiOrStr
from .enums.protocol_policy import ProtocolPolicyOrStr
from .enums.region_name_variant_xtjcax import RegionNameVariantXtjcaxOrStr
from .enums.resource_type_origin import ResourceTypeOriginOrStr


class Origin(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the origin resource."""

    resource_type: Optional[ResourceTypeOriginOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type of the origin resource (Instance)."""

    region_name: Optional[RegionNameVariantXtjcaxOrStr] = Field(default=UNSET, alias="regionName")
    """The AWS Region name of the origin resource."""

    protocol_policy: Optional[ProtocolPolicyOrStr] = Field(default=UNSET, alias="protocolPolicy")
    """The protocol that your Amazon Lightsail distribution uses when establishing a connection with your origin to pull
    content."""

    response_timeout: Optional[int] = Field(default=UNSET, alias="responseTimeout")
    """The amount of time, in seconds, that the distribution waits for a response after forwarding a request to the
    origin. The minimum timeout is 1 second, the maximum is 60 seconds, and the default (if you don't specify otherwise)
    is 30 seconds."""

    ip_address_type: Optional[IpAddressTypeAmazonLightsailDistributionsApiOrStr] = Field(
        default=UNSET, alias="ipAddressType"
    )
    """The IP address type that the distribution uses when connecting to the origin. The possible values are ipv4 for
    IPv4 only, ipv6 for IPv6 only, and dualstack for IPv4 and IPv6."""

    is_private_origin_access_enabled: Optional[bool] = Field(default=UNSET, alias="isPrivateOriginAccessEnabled")
    """Specifies whether private origin access is enabled for the distribution's origin. With private origin access, the
    distribution can serve objects that aren't publicly accessible from a Lightsail bucket. This applies when you set
    the bucket's getObject access rule to private. It also applies when you set getObject to public but set individual
    objects to private."""


class OriginDict(TypedDict):
    name: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOriginOrStr]
    region_name: NotRequired[RegionNameVariantXtjcaxOrStr]
    protocol_policy: NotRequired[ProtocolPolicyOrStr]
    response_timeout: NotRequired[int]
    ip_address_type: NotRequired[IpAddressTypeAmazonLightsailDistributionsApiOrStr]
    is_private_origin_access_enabled: NotRequired[bool]
