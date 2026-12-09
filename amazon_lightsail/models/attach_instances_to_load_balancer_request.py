from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachInstancesToLoadBalancerRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer."""

    instance_names: list[str] = Field(alias="instanceNames")
    """An array of strings representing the instance name(s) you want to attach to your load balancer. An instance must
    be running before you can attach it to your load balancer. There are no additional limits on the number of instances
    you can attach to your load balancer, aside from the limit of Lightsail instances you can create in your account
    (20)."""


class AttachInstancesToLoadBalancerRequestDict(TypedDict):
    load_balancer_name: str
    instance_names: list[str]
