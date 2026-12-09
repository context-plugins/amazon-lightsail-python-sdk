from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer import LoadBalancer, LoadBalancerDict


class GetLoadBalancerResult(SdkBaseModel):
    load_balancer: Optional[LoadBalancer] = Field(default=UNSET, alias="loadBalancer")


class GetLoadBalancerResultDict(TypedDict):
    load_balancer: NotRequired[LoadBalancerDict]
