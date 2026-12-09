from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDiskSnapshotRequest(SdkBaseModel):
    disk_snapshot_name: str = Field(alias="diskSnapshotName")
    """The name of the disk snapshot (my-disk-snapshot)."""


class GetDiskSnapshotRequestDict(TypedDict):
    disk_snapshot_name: str
