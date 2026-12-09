from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStaticIpRequest(SdkBaseModel):
    static_ip_name: str = Field(alias="staticIpName")
    """The name of the static IP in Lightsail."""


class GetStaticIpRequestDict(TypedDict):
    static_ip_name: str
