from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_monitored_resource_info import ResourceTypeMonitoredResourceInfoOrStr


class MonitoredResourceInfo(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the resource being monitored."""

    name: Optional[str] = UNSET
    """The name of the Lightsail resource being monitored."""

    resource_type: Optional[ResourceTypeMonitoredResourceInfoOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type of the resource being monitored. Instances, load balancers, and relational databases
    are the only Lightsail resources that can currently be monitored by alarms."""


class MonitoredResourceInfoDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    resource_type: NotRequired[ResourceTypeMonitoredResourceInfoOrStr]
