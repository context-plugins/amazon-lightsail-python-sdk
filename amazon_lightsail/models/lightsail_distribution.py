from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cache_behavior import CacheBehavior, CacheBehaviorDict
from .cache_behavior_per_path import CacheBehaviorPerPath, CacheBehaviorPerPathDict
from .cache_settings import CacheSettings, CacheSettingsDict
from .distribution_custom_error_response import DistributionCustomErrorResponse, DistributionCustomErrorResponseDict
from .enums.ip_address_type_lightsail_distribution import IpAddressTypeLightsailDistributionOrStr
from .enums.resource_type_lightsail_distribution import ResourceTypeLightsailDistributionOrStr
from .origin import Origin, OriginDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict
from .waf_config import WafConfig, WafConfigDict


class LightsailDistribution(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the distribution."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the distribution."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail
    distribution. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the distribution was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeLightsailDistributionOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (Distribution)."""

    alternative_domain_names: Optional[list[str]] = Field(default=UNSET, alias="alternativeDomainNames")
    """The alternate domain names of the distribution."""

    status: Optional[str] = UNSET
    """The status of the distribution."""

    is_enabled: Optional[bool] = Field(default=UNSET, alias="isEnabled")
    """Indicates whether the distribution is enabled."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name of the distribution."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID of the bundle currently applied to the distribution."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the SSL/TLS certificate attached to the distribution, if any."""

    origin: Optional[Origin] = UNSET
    origin_public_dns: Optional[str] = Field(default=UNSET, alias="originPublicDNS")
    """The public DNS of the origin."""

    default_cache_behavior: Optional[CacheBehavior] = Field(default=UNSET, alias="defaultCacheBehavior")
    cache_behavior_settings: Optional[CacheSettings] = Field(default=UNSET, alias="cacheBehaviorSettings")
    cache_behaviors: Optional[list[CacheBehaviorPerPath]] = Field(default=UNSET, alias="cacheBehaviors")
    """An array of objects that describe the per-path cache behavior of the distribution."""

    able_to_update_bundle: Optional[bool] = Field(default=UNSET, alias="ableToUpdateBundle")
    """Indicates whether the bundle that is currently applied to your distribution, specified using the distributionName
    parameter, can be changed to another bundle. Use the UpdateDistributionBundle action to change your distribution's
    bundle."""

    ip_address_type: Optional[IpAddressTypeLightsailDistributionOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address type of the distribution. The possible values are ipv4 for IPv4 only, and dualstack for IPv4 and
    IPv6."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    viewer_minimum_tls_protocol_version: Optional[str] = Field(default=UNSET, alias="viewerMinimumTlsProtocolVersion")
    """The minimum TLS protocol version that the distribution can use to communicate with viewers."""

    default_root_object: Optional[str] = Field(default=UNSET, alias="defaultRootObject")
    """The object (for example, index.html) that the distribution returns when a viewer requests the root URL of the
    distribution (/) instead of a specific object."""

    custom_error_responses: Optional[list[DistributionCustomErrorResponse]] = Field(
        default=UNSET, alias="customErrorResponses"
    )
    """An array of objects that describe the custom error responses configured for the distribution."""

    waf: Optional[WafConfig] = UNSET


class LightsailDistributionDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeLightsailDistributionOrStr]
    alternative_domain_names: NotRequired[list[str]]
    status: NotRequired[str]
    is_enabled: NotRequired[bool]
    domain_name: NotRequired[str]
    bundle_id: NotRequired[str]
    certificate_name: NotRequired[str]
    origin: NotRequired[OriginDict]
    origin_public_dns: NotRequired[str]
    default_cache_behavior: NotRequired[CacheBehaviorDict]
    cache_behavior_settings: NotRequired[CacheSettingsDict]
    cache_behaviors: NotRequired[list[CacheBehaviorPerPathDict]]
    able_to_update_bundle: NotRequired[bool]
    ip_address_type: NotRequired[IpAddressTypeLightsailDistributionOrStr]
    tags: NotRequired[list[TagModelDict]]
    viewer_minimum_tls_protocol_version: NotRequired[str]
    default_root_object: NotRequired[str]
    custom_error_responses: NotRequired[list[DistributionCustomErrorResponseDict]]
    waf: NotRequired[WafConfigDict]
