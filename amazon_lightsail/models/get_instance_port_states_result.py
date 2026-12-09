from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_port_state import InstancePortState, InstancePortStateDict


class GetInstancePortStatesResult(SdkBaseModel):
    port_states: Optional[list[InstancePortState]] = Field(default=UNSET, alias="portStates")
    """An array of objects that describe the firewall port states for the specified instance."""


class GetInstancePortStatesResultDict(TypedDict):
    port_states: NotRequired[list[InstancePortStateDict]]
