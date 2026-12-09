from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachStaticIpRequest(SdkBaseModel):
    static_ip_name: str = Field(alias="staticIpName")
    """The name of the static IP."""

    instance_name: str = Field(alias="instanceName")
    """The instance name to which you want to attach the static IP address."""


class AttachStaticIpRequestDict(TypedDict):
    static_ip_name: str
    instance_name: str
