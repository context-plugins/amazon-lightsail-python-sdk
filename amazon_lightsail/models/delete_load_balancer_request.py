from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLoadBalancerRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer you want to delete."""


class DeleteLoadBalancerRequestDict(TypedDict):
    load_balancer_name: str
