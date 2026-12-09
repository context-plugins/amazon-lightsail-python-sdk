from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskMap(SdkBaseModel):
    original_disk_path: Optional[str] = Field(default=UNSET, alias="originalDiskPath")
    """The original disk path exposed to the instance (for example, /dev/sdh)."""

    new_disk_name: Optional[str] = Field(default=UNSET, alias="newDiskName")
    """The new disk name (my-new-disk)."""


class DiskMapDict(TypedDict):
    original_disk_path: NotRequired[str]
    new_disk_name: NotRequired[str]
