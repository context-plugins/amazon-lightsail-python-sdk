from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_get_instance_access_details_request import ProtocolGetInstanceAccessDetailsRequestOrStr


class GetInstanceAccessDetailsRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance to access."""

    protocol: Optional[ProtocolGetInstanceAccessDetailsRequestOrStr] = UNSET
    """The protocol to use to connect to your instance. Defaults to ssh."""


class GetInstanceAccessDetailsRequestDict(TypedDict):
    instance_name: str
    protocol: NotRequired[ProtocolGetInstanceAccessDetailsRequestOrStr]
