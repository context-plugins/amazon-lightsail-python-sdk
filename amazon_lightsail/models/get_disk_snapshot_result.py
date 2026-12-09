from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_snapshot import DiskSnapshot, DiskSnapshotDict


class GetDiskSnapshotResult(SdkBaseModel):
    disk_snapshot: Optional[DiskSnapshot] = Field(default=UNSET, alias="diskSnapshot")


class GetDiskSnapshotResultDict(TypedDict):
    disk_snapshot: NotRequired[DiskSnapshotDict]
