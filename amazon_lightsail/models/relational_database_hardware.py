from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationalDatabaseHardware(SdkBaseModel):
    cpu_count: Optional[int] = Field(default=UNSET, alias="cpuCount")
    """The number of vCPUs for the database."""

    disk_size_in_gb: Optional[int] = Field(default=UNSET, alias="diskSizeInGb")
    """The size of the disk for the database."""

    ram_size_in_gb: Optional[float] = Field(default=UNSET, alias="ramSizeInGb")
    """The amount of RAM in GB for the database."""


class RelationalDatabaseHardwareDict(TypedDict):
    cpu_count: NotRequired[int]
    disk_size_in_gb: NotRequired[int]
    ram_size_in_gb: NotRequired[float]
