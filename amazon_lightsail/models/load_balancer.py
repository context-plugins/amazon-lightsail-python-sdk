from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ip_address_type_load_balancer import IpAddressTypeLoadBalancerOrStr
from .enums.protocol_amazon_lightsail_load_balancers_api import ProtocolAmazonLightsailLoadBalancersApiOrStr
from .enums.resource_type_load_balancer import ResourceTypeLoadBalancerOrStr
from .enums.state_amazon_lightsail_load_balancers_api import StateAmazonLightsailLoadBalancersApiOrStr
from .instance_health_summary import InstanceHealthSummary, InstanceHealthSummaryDict
from .load_balancer_tls_certificate_summary import (
    LoadBalancerTlsCertificateSummary,
    LoadBalancerTlsCertificateSummaryDict,
)
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class LoadBalancer(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the load balancer (my-load-balancer)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the load balancer."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail load
    balancer. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when your load balancer was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeLoadBalancerOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type (LoadBalancer."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    dns_name: Optional[str] = Field(default=UNSET, alias="dnsName")
    """The DNS name of your Lightsail load balancer."""

    state: Optional[StateAmazonLightsailLoadBalancersApiOrStr] = UNSET
    """The status of your load balancer. Valid values are below."""

    protocol: Optional[ProtocolAmazonLightsailLoadBalancersApiOrStr] = UNSET
    """The protocol you have enabled for your load balancer. Valid values are below. You can't just have HTTP_HTTPS, but
    you can have just HTTP."""

    public_ports: Optional[list[int]] = Field(default=UNSET, alias="publicPorts")
    """An array of public port settings for your load balancer. For HTTP, use port 80. For HTTPS, use port 443."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The path you specified to perform your health checks. If no path is specified, the load balancer tries to make a
    request to the default (root) page."""

    instance_port: Optional[int] = Field(default=UNSET, alias="instancePort")
    """The port where the load balancer will direct traffic to your Lightsail instances. For HTTP traffic, it's port 80.
    For HTTPS traffic, it's port 443."""

    instance_health_summary: Optional[list[InstanceHealthSummary]] = Field(default=UNSET, alias="instanceHealthSummary")
    """An array of InstanceHealthSummary objects describing the health of the load balancer."""

    tls_certificate_summaries: Optional[list[LoadBalancerTlsCertificateSummary]] = Field(
        default=UNSET, alias="tlsCertificateSummaries"
    )
    """An array of LoadBalancerTlsCertificateSummary objects that provide additional information about the SSL/TLS
    certificates. For example, if true, the certificate is attached to the load balancer."""

    configuration_options: Optional[dict[str, str]] = Field(default=UNSET, alias="configurationOptions")
    """A string to string map of the configuration options for your load balancer. Valid values are listed below."""

    ip_address_type: Optional[IpAddressTypeLoadBalancerOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address type of the load balancer. The possible values are ipv4 for IPv4 only, ipv6 for IPv6 only, and
    dualstack for IPv4 and IPv6."""

    https_redirection_enabled: Optional[bool] = Field(default=UNSET, alias="httpsRedirectionEnabled")
    """A Boolean value that indicates whether HTTPS redirection is enabled for the load balancer."""

    tls_policy_name: Optional[str] = Field(default=UNSET, alias="tlsPolicyName")
    """The name of the TLS security policy for the load balancer."""


class LoadBalancerDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeLoadBalancerOrStr]
    tags: NotRequired[list[TagModelDict]]
    dns_name: NotRequired[str]
    state: NotRequired[StateAmazonLightsailLoadBalancersApiOrStr]
    protocol: NotRequired[ProtocolAmazonLightsailLoadBalancersApiOrStr]
    public_ports: NotRequired[list[int]]
    health_check_path: NotRequired[str]
    instance_port: NotRequired[int]
    instance_health_summary: NotRequired[list[InstanceHealthSummaryDict]]
    tls_certificate_summaries: NotRequired[list[LoadBalancerTlsCertificateSummaryDict]]
    configuration_options: NotRequired[dict[str, str]]
    ip_address_type: NotRequired[IpAddressTypeLoadBalancerOrStr]
    https_redirection_enabled: NotRequired[bool]
    tls_policy_name: NotRequired[str]
