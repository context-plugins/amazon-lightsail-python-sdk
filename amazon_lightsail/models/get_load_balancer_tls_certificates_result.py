from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_tls_certificate import LoadBalancerTlsCertificate, LoadBalancerTlsCertificateDict


class GetLoadBalancerTlsCertificatesResult(SdkBaseModel):
    tls_certificates: Optional[list[LoadBalancerTlsCertificate]] = Field(default=UNSET, alias="tlsCertificates")
    """An array of LoadBalancerTlsCertificate objects describing your SSL/TLS certificates."""


class GetLoadBalancerTlsCertificatesResultDict(TypedDict):
    tls_certificates: NotRequired[list[LoadBalancerTlsCertificateDict]]
