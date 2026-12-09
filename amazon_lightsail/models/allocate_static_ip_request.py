from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AllocateStaticIpRequest(SdkBaseModel):
    static_ip_name: str = Field(alias="staticIpName")
    """The name of the static IP address."""


class AllocateStaticIpRequestDict(TypedDict):
    static_ip_name: str
