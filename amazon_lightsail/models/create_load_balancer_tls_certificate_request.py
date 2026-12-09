from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateLoadBalancerTlsCertificateRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The load balancer name where you want to create the SSL/TLS certificate."""

    certificate_name: str = Field(alias="certificateName")
    """The SSL/TLS certificate name. You can have up to 10 certificates in your account at one time. Each Lightsail load
    balancer can have up to 2 certificates associated with it at one time. There is also an overall limit to the number
    of certificates that can be issue in a 365-day period. For more information, see Limits."""

    certificate_domain_name: str = Field(alias="certificateDomainName")
    """The domain name (example.com) for your SSL/TLS certificate."""

    certificate_alternative_names: Optional[list[str]] = Field(default=UNSET, alias="certificateAlternativeNames")
    """An array of strings listing alternative domains and subdomains for your SSL/TLS certificate. Lightsail will
    de-dupe the names for you. You can have a maximum of 9 alternative names (in addition to the 1 primary domain). We
    do not support wildcards (*.example.com)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateLoadBalancerTlsCertificateRequestDict(TypedDict):
    load_balancer_name: str
    certificate_name: str
    certificate_domain_name: str
    certificate_alternative_names: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
