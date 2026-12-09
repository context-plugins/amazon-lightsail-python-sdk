from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RebootInstanceRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance to reboot."""


class RebootInstanceRequestDict(TypedDict):
    instance_name: str
