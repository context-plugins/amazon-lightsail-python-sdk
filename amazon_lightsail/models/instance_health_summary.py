from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_health import InstanceHealthOrStr
from .enums.instance_health_reason import InstanceHealthReasonOrStr


class InstanceHealthSummary(SdkBaseModel):
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The name of the Lightsail instance for which you are requesting health check data."""

    instance_health: Optional[InstanceHealthOrStr] = Field(default=UNSET, alias="instanceHealth")
    """Describes the overall instance health. Valid values are below."""

    instance_health_reason: Optional[InstanceHealthReasonOrStr] = Field(default=UNSET, alias="instanceHealthReason")
    """More information about the instance health. If the instanceHealth is healthy, then an instanceHealthReason value
    is not provided. If instanceHealth is initial, the instanceHealthReason value can be one of the following:
    Lb.RegistrationInProgress - The target instance is in the process of being registered with the load balancer.
    Lb.InitialHealthChecking - The Lightsail load balancer is still sending the target instance the minimum number of
    health checks required to determine its health status. If instanceHealth is unhealthy, the instanceHealthReason
    value can be one of the following: Instance."""


class InstanceHealthSummaryDict(TypedDict):
    instance_name: NotRequired[str]
    instance_health: NotRequired[InstanceHealthOrStr]
    instance_health_reason: NotRequired[InstanceHealthReasonOrStr]
