from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .port_info import PortInfo, PortInfoDict


class PutInstancePublicPortsRequest(SdkBaseModel):
    port_infos: list[PortInfo] = Field(alias="portInfos")
    """An array of objects to describe the ports to open for the specified instance."""

    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which to open ports."""


class PutInstancePublicPortsRequestDict(TypedDict):
    port_infos: list[PortInfoDict]
    instance_name: str
