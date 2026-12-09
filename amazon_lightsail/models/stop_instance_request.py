from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopInstanceRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance (a virtual private server) to stop."""

    force: Optional[bool] = UNSET
    """When set to True, forces a Lightsail instance that is stuck in a stopping state to stop. Only use the force
    parameter if your instance is stuck in the stopping state. In any other state, your instance should stop normally
    without adding this parameter to your API request."""


class StopInstanceRequestDict(TypedDict):
    instance_name: str
    force: NotRequired[bool]
