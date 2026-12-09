from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_amazon_lightsail_load_balancers_api import IpAddressTypeAmazonLightsailLoadBalancersApiOrStr
from .tag_model import TagModel, TagModelDict


class CreateLoadBalancerRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of your load balancer."""

    instance_port: int = Field(alias="instancePort")
    """The instance port where you're creating your load balancer."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The path you provided to perform the load balancer health check. If you didn't specify a health check path,
    Lightsail uses the root path of your website ("/"). You may want to specify a custom health check path other than
    the root of your application if your home page loads slowly or has a lot of media or scripting on it."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the SSL/TLS certificate. If you specify certificateName, then certificateDomainName is required (and
    vice-versa)."""

    certificate_domain_name: Optional[str] = Field(default=UNSET, alias="certificateDomainName")
    """The domain name with which your certificate is associated (example.com). If you specify certificateDomainName,
    then certificateName is required (and vice-versa)."""

    certificate_alternative_names: Optional[list[str]] = Field(default=UNSET, alias="certificateAlternativeNames")
    """The optional alternative domains and subdomains to use with your SSL/TLS certificate (www.example.com,
    example.com, m.example.com, blog.example.com)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""

    ip_address_type: Optional[IpAddressTypeAmazonLightsailLoadBalancersApiOrStr] = Field(
        default=UNSET, alias="ipAddressType"
    )
    """The IP address type for the load balancer. The possible values are ipv4 for IPv4 only, ipv6 for IPv6 only, and
    dualstack for IPv4 and IPv6. The default value is dualstack."""

    tls_policy_name: Optional[str] = Field(default=UNSET, alias="tlsPolicyName")
    """The name of the TLS policy to apply to the load balancer. Use the GetLoadBalancerTlsPolicies action to get a list
    of TLS policy names that you can specify. For more information about load balancer TLS policies, see Configuring TLS
    security policies on your Amazon Lightsail load balancers in the Amazon Lightsail Developer Guide."""


class CreateLoadBalancerRequestDict(TypedDict):
    load_balancer_name: str
    instance_port: int
    health_check_path: NotRequired[str]
    certificate_name: NotRequired[str]
    certificate_domain_name: NotRequired[str]
    certificate_alternative_names: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    ip_address_type: NotRequired[IpAddressTypeAmazonLightsailLoadBalancersApiOrStr]
    tls_policy_name: NotRequired[str]
