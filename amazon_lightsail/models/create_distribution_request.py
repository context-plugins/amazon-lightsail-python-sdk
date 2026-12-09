from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_behavior import CacheBehavior, CacheBehaviorDict
from .cache_behavior_per_path import CacheBehaviorPerPath, CacheBehaviorPerPathDict
from .cache_settings import CacheSettings, CacheSettingsDict
from .distribution_custom_error_response import DistributionCustomErrorResponse, DistributionCustomErrorResponseDict
from .enums.ip_address_type_create_distribution_request import IpAddressTypeCreateDistributionRequestOrStr
from .enums.viewer_minimum_tls_protocol_version import ViewerMinimumTlsProtocolVersionOrStr
from .input_origin import InputOrigin, InputOriginDict
from .tag_model import TagModel, TagModelDict
from .waf_rule import WafRule, WafRuleDict


class CreateDistributionRequest(SdkBaseModel):
    distribution_name: str = Field(alias="distributionName")
    """The name for the distribution."""

    origin: InputOrigin
    default_cache_behavior: CacheBehavior = Field(alias="defaultCacheBehavior")
    cache_behavior_settings: Optional[CacheSettings] = Field(default=UNSET, alias="cacheBehaviorSettings")
    cache_behaviors: Optional[list[CacheBehaviorPerPath]] = Field(default=UNSET, alias="cacheBehaviors")
    """An array of objects that describe the per-path cache behavior for the distribution."""

    bundle_id: str = Field(alias="bundleId")
    """The bundle ID to use for the distribution. A distribution bundle describes the specifications of your
    distribution, such as the monthly cost and monthly network transfer quota. Use the GetDistributionBundles action to
    get a list of distribution bundle IDs that you can specify."""

    ip_address_type: Optional[IpAddressTypeCreateDistributionRequestOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address type for the distribution. The possible values are ipv4 for IPv4 only, and dualstack for IPv4 and
    IPv6. The default value is dualstack."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the distribution during create. Use the TagResource action to tag a
    resource after it's created."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the SSL/TLS certificate that you want to attach to the distribution. Use the GetCertificates action
    to get a list of certificate names that you can specify."""

    viewer_minimum_tls_protocol_version: Optional[ViewerMinimumTlsProtocolVersionOrStr] = Field(
        default=UNSET, alias="viewerMinimumTlsProtocolVersion"
    )
    """The minimum TLS protocol version for the SSL/TLS certificate."""

    enable_private_origin_access: Optional[bool] = Field(default=UNSET, alias="enablePrivateOriginAccess")
    """Specifies whether to enable private origin access for the distribution. With private origin access, the
    distribution can serve objects that aren't publicly accessible from a Lightsail bucket. Lightsail grants the
    distribution permission to read the bucket's objects. Enabling private origin access doesn't change the bucket's
    access settings, and you can still retrieve publicly accessible objects directly from the bucket's endpoint. You can
    enable private origin access only when the distribution's origin is a Lightsail bucket. If the origin is another
    resource type, the request fails."""

    default_root_object: Optional[str] = Field(default=UNSET, alias="defaultRootObject")
    """The object (for example, index.html) that the distribution returns when a viewer requests the root URL of the
    distribution (/) instead of a specific object. The object that you specify must be available from the origin."""

    custom_error_responses: Optional[list[DistributionCustomErrorResponse]] = Field(
        default=UNSET, alias="customErrorResponses"
    )
    """An array of objects that describe the custom error responses for the distribution. With a custom error response,
    you can specify the page to return when the origin responds with a given HTTP error code. You can also specify the
    HTTP status code to send to the viewer."""

    enable_waf: Optional[bool] = Field(default=UNSET, alias="enableWaf")
    """Specifies whether to enable Web Application Firewall (WAF) for the distribution. WAF inspects viewer requests and
    blocks requests that match the WAF rule groups that you enable. When you enable WAF without specifying the wafRules
    parameter, the distribution has no WAF rule groups enabled and doesn't block any requests. WAF is available only for
    distributions that use the medium_1_0 or large_1_0 bundle."""

    waf_rules: Optional[list[WafRule]] = Field(default=UNSET, alias="wafRules")
    """An array of objects that describe the WAF rule groups to enable for the distribution. The WAF rule groups that
    you can specify depend on the bundle of the distribution: medium_1_0 – Supports the AWSManagedRulesCommonRuleSet,
    AWSManagedRulesKnownBadInputsRuleSet, and AWSManagedRulesAnonymousIpList rule groups. large_1_0 – Supports the rule
    groups for medium_1_0, plus AWSManagedRulesAdminProtectionRuleSet, AWSManagedRulesSQLiRuleSet,
    AWSManagedRulesLinuxRuleSet, AWSManagedRulesUnixRuleSet, AWSManagedRulesWindowsRuleSet, AWSManagedRulesPHPRuleSet,
    AWSManagedRulesWordPressRuleSet, AWSManagedRulesA"""


class CreateDistributionRequestDict(TypedDict):
    distribution_name: str
    origin: InputOriginDict
    default_cache_behavior: CacheBehaviorDict
    cache_behavior_settings: NotRequired[CacheSettingsDict]
    cache_behaviors: NotRequired[list[CacheBehaviorPerPathDict]]
    bundle_id: str
    ip_address_type: NotRequired[IpAddressTypeCreateDistributionRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
    certificate_name: NotRequired[str]
    viewer_minimum_tls_protocol_version: NotRequired[ViewerMinimumTlsProtocolVersionOrStr]
    enable_private_origin_access: NotRequired[bool]
    default_root_object: NotRequired[str]
    custom_error_responses: NotRequired[list[DistributionCustomErrorResponseDict]]
    enable_waf: NotRequired[bool]
    waf_rules: NotRequired[list[WafRuleDict]]
