from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk import Disk, DiskDict


class GetDiskResult(SdkBaseModel):
    disk: Optional[Disk] = UNSET


class GetDiskResultDict(TypedDict):
    disk: NotRequired[DiskDict]
