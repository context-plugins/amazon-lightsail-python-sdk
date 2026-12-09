from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .port_info import PortInfo, PortInfoDict


class OpenInstancePublicPortsRequest(SdkBaseModel):
    port_info: PortInfo = Field(alias="portInfo")
    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which to open ports."""


class OpenInstancePublicPortsRequestDict(TypedDict):
    port_info: PortInfoDict
    instance_name: str
