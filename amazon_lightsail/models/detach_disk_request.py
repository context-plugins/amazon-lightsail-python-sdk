from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachDiskRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The unique name of the disk you want to detach from your instance (my-disk)."""


class DetachDiskRequestDict(TypedDict):
    disk_name: str
