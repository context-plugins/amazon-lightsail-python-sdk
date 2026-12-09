from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDiskRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The name of the disk (my-disk)."""


class GetDiskRequestDict(TypedDict):
    disk_name: str
