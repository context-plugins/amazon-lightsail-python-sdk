from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteKnownHostKeysRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which you want to reset the host key or certificate."""


class DeleteKnownHostKeysRequestDict(TypedDict):
    instance_name: str
