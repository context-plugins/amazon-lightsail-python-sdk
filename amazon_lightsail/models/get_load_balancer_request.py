from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLoadBalancerRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer."""


class GetLoadBalancerRequestDict(TypedDict):
    load_balancer_name: str
