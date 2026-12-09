from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    """The disk name."""

    path: Optional[str] = UNSET
    """The disk path."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB (32)."""

    is_system_disk: Optional[bool] = Field(default=UNSET, alias="isSystemDisk")
    """A Boolean value indicating whether this disk is a system disk (has an operating system loaded on it)."""


class DiskInfoDict(TypedDict):
    name: NotRequired[str]
    path: NotRequired[str]
    size_in_gb: NotRequired[int]
    is_system_disk: NotRequired[bool]
