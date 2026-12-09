from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_behavior import CacheBehavior, CacheBehaviorDict
from .cache_behavior_per_path import CacheBehaviorPerPath, CacheBehaviorPerPathDict
from .cache_settings import CacheSettings, CacheSettingsDict
from .distribution_custom_error_response import DistributionCustomErrorResponse, DistributionCustomErrorResponseDict
from .enums.viewer_minimum_tls_protocol_version_update_distribution_request import (
    ViewerMinimumTlsProtocolVersionUpdateDistributionRequestOrStr,
)
from .input_origin import InputOrigin, InputOriginDict
from .waf_rule import WafRule, WafRuleDict


class UpdateDistributionRequest(SdkBaseModel):
    distribution_name: str = Field(alias="distributionName")
    """The name of the distribution to update. Use the GetDistributions action to get a list of distribution names that
    you can specify."""

    origin: Optional[InputOrigin] = UNSET
    default_cache_behavior: Optional[CacheBehavior] = Field(default=UNSET, alias="defaultCacheBehavior")
    cache_behavior_settings: Optional[CacheSettings] = Field(default=UNSET, alias="cacheBehaviorSettings")
    cache_behaviors: Optional[list[CacheBehaviorPerPath]] = Field(default=UNSET, alias="cacheBehaviors")
    """An array of objects that describe the per-path cache behavior for the distribution."""

    is_enabled: Optional[bool] = Field(default=UNSET, alias="isEnabled")
    """Indicates whether to enable the distribution."""

    viewer_minimum_tls_protocol_version: Optional[
        ViewerMinimumTlsProtocolVersionUpdateDistributionRequestOrStr
    ] = Field(default=UNSET, alias="viewerMinimumTlsProtocolVersion")
    """Use this parameter to update the minimum TLS protocol version for the SSL/TLS certificate that's attached to the
    distribution."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the SSL/TLS certificate that you want to attach to the distribution. Only certificates with a status
    of ISSUED can be attached to a distribution. Use the GetCertificates action to get a list of certificate names that
    you can specify."""

    use_default_certificate: Optional[bool] = Field(default=UNSET, alias="useDefaultCertificate")
    """Indicates whether the default SSL/TLS certificate is attached to the distribution. The default value is true.
    When true, the distribution uses the default domain name such as d111111abcdef8.cloudfront.net. Set this value to
    false to attach a new certificate to the distribution."""

    enable_private_origin_access: Optional[bool] = Field(default=UNSET, alias="enablePrivateOriginAccess")
    """Specifies whether to enable private origin access for the distribution. With private origin access, the
    distribution can serve objects that aren't publicly accessible from a Lightsail bucket. Lightsail grants the
    distribution permission to read the bucket's objects. Enabling private origin access doesn't change the bucket's
    access settings, and you can still retrieve publicly accessible objects directly from the bucket's endpoint. When
    you include this parameter, you must also include the origin parameter with the resource name, even if the origin is
    not changing. You can enable private origin"""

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
    distributions that use the medium_1_0 or large_1_0 bundle. Setting this parameter to false disables WAF for the
    distribution and removes its WAF rule groups. You must enable the WAF rule groups again if you enable WAF again."""

    waf_rules: Optional[list[WafRule]] = Field(default=UNSET, alias="wafRules")
    """An array of objects that describe the WAF rule groups to enable for the distribution. The array that you specify
    replaces the existing WAF rule groups of the distribution. To keep a WAF rule group enabled, include it in the
    array. To disable all WAF rule groups, specify an empty array. You can specify this parameter only when WAF is
    enabled for the distribution. The WAF rule groups that you can specify depend on the bundle of the distribution:
    medium_1_0 – Supports the AWSManagedRulesCommonRuleSet, AWSManagedRulesKnownBadInputsRuleSet, and
    AWSManagedRulesAnonymousIpList rule groups. large_1_0"""


class UpdateDistributionRequestDict(TypedDict):
    distribution_name: str
    origin: NotRequired[InputOriginDict]
    default_cache_behavior: NotRequired[CacheBehaviorDict]
    cache_behavior_settings: NotRequired[CacheSettingsDict]
    cache_behaviors: NotRequired[list[CacheBehaviorPerPathDict]]
    is_enabled: NotRequired[bool]
    viewer_minimum_tls_protocol_version: NotRequired[ViewerMinimumTlsProtocolVersionUpdateDistributionRequestOrStr]
    certificate_name: NotRequired[str]
    use_default_certificate: NotRequired[bool]
    enable_private_origin_access: NotRequired[bool]
    default_root_object: NotRequired[str]
    custom_error_responses: NotRequired[list[DistributionCustomErrorResponseDict]]
    enable_waf: NotRequired[bool]
    waf_rules: NotRequired[list[WafRuleDict]]
