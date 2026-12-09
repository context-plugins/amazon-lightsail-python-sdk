from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk import Disk, DiskDict


class InstanceHardware(SdkBaseModel):
    cpu_count: Optional[int] = Field(default=UNSET, alias="cpuCount")
    """The number of vCPUs the instance has."""

    disks: Optional[list[Disk]] = UNSET
    """The disks attached to the instance."""

    ram_size_in_gb: Optional[float] = Field(default=UNSET, alias="ramSizeInGb")
    """The amount of RAM in GB on the instance (1.0)."""


class InstanceHardwareDict(TypedDict):
    cpu_count: NotRequired[int]
    disks: NotRequired[list[DiskDict]]
    ram_size_in_gb: NotRequired[float]
