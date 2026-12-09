from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachStaticIpRequest(SdkBaseModel):
    static_ip_name: str = Field(alias="staticIpName")
    """The name of the static IP to detach from the instance."""


class DetachStaticIpRequestDict(TypedDict):
    static_ip_name: str
