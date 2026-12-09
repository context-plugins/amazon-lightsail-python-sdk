from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachDiskRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The unique Lightsail disk name (my-disk)."""

    instance_name: str = Field(alias="instanceName")
    """The name of the Lightsail instance where you want to utilize the storage disk."""

    disk_path: str = Field(alias="diskPath")
    """The disk path to expose to the instance (/dev/xvdf)."""

    auto_mounting: Optional[bool] = Field(default=UNSET, alias="autoMounting")
    """A Boolean value used to determine the automatic mounting of a storage volume to a virtual computer. The default
    value is False. This value only applies to Lightsail for Research resources."""


class AttachDiskRequestDict(TypedDict):
    disk_name: str
    instance_name: str
    disk_path: str
    auto_mounting: NotRequired[bool]
