from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachInstancesFromLoadBalancerRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the Lightsail load balancer."""

    instance_names: list[str] = Field(alias="instanceNames")
    """An array of strings containing the names of the instances you want to detach from the load balancer."""


class DetachInstancesFromLoadBalancerRequestDict(TypedDict):
    load_balancer_name: str
    instance_names: list[str]
