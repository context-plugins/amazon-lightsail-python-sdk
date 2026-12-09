from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .static_ip import StaticIp, StaticIpDict


class GetStaticIpResult(SdkBaseModel):
    static_ip: Optional[StaticIp] = Field(default=UNSET, alias="staticIp")


class GetStaticIpResultDict(TypedDict):
    static_ip: NotRequired[StaticIpDict]
