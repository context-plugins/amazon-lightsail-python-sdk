from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceStateRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance to get state information about."""


class GetInstanceStateRequestDict(TypedDict):
    instance_name: str
