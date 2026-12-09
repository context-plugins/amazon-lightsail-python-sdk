from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDiskSnapshotRequest(SdkBaseModel):
    disk_snapshot_name: str = Field(alias="diskSnapshotName")
    """The name of the disk snapshot you want to delete (my-disk-snapshot)."""


class DeleteDiskSnapshotRequestDict(TypedDict):
    disk_snapshot_name: str
