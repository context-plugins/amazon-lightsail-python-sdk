from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_port_info import InstancePortInfo, InstancePortInfoDict
from .monthly_transfer import MonthlyTransfer, MonthlyTransferDict


class InstanceNetworking(SdkBaseModel):
    monthly_transfer: Optional[MonthlyTransfer] = Field(default=UNSET, alias="monthlyTransfer")
    ports: Optional[list[InstancePortInfo]] = UNSET
    """An array of key-value pairs containing information about the ports on the instance."""


class InstanceNetworkingDict(TypedDict):
    monthly_transfer: NotRequired[MonthlyTransferDict]
    ports: NotRequired[list[InstancePortInfoDict]]
