from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteInstanceSnapshotRequest(SdkBaseModel):
    instance_snapshot_name: str = Field(alias="instanceSnapshotName")
    """The name of the snapshot to delete."""


class DeleteInstanceSnapshotRequestDict(TypedDict):
    instance_snapshot_name: str
