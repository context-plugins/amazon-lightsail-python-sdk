from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachLoadBalancerTlsCertificateRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer to which you want to associate the SSL/TLS certificate."""

    certificate_name: str = Field(alias="certificateName")
    """The name of your SSL/TLS certificate."""


class AttachLoadBalancerTlsCertificateRequestDict(TypedDict):
    load_balancer_name: str
    certificate_name: str
