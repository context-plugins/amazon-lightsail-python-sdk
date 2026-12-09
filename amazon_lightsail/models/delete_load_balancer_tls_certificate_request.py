from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLoadBalancerTlsCertificateRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The load balancer name."""

    certificate_name: str = Field(alias="certificateName")
    """The SSL/TLS certificate name."""

    force: Optional[bool] = UNSET
    """When true, forces the deletion of an SSL/TLS certificate. There can be two certificates associated with a
    Lightsail load balancer: the primary and the backup. The force parameter is required when the primary SSL/TLS
    certificate is in use by an instance attached to the load balancer."""


class DeleteLoadBalancerTlsCertificateRequestDict(TypedDict):
    load_balancer_name: str
    certificate_name: str
    force: NotRequired[bool]
