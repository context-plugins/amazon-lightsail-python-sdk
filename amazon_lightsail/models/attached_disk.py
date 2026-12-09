from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachedDisk(SdkBaseModel):
    path: Optional[str] = UNSET
    """The path of the disk (/dev/xvdf)."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB."""


class AttachedDiskDict(TypedDict):
    path: NotRequired[str]
    size_in_gb: NotRequired[int]
