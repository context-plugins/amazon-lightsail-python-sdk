from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLoadBalancerTlsCertificatesRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer you associated with your SSL/TLS certificate."""


class GetLoadBalancerTlsCertificatesRequestDict(TypedDict):
    load_balancer_name: str
