from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstancePortStatesRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which to return firewall port states."""


class GetInstancePortStatesRequestDict(TypedDict):
    instance_name: str
