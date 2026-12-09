from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoadBalancerTlsCertificateSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the SSL/TLS certificate."""

    is_attached: Optional[bool] = Field(default=UNSET, alias="isAttached")
    """When true, the SSL/TLS certificate is attached to the Lightsail load balancer."""


class LoadBalancerTlsCertificateSummaryDict(TypedDict):
    name: NotRequired[str]
    is_attached: NotRequired[bool]
