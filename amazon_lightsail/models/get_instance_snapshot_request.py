from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceSnapshotRequest(SdkBaseModel):
    instance_snapshot_name: str = Field(alias="instanceSnapshotName")
    """The name of the snapshot for which you are requesting information."""


class GetInstanceSnapshotRequestDict(TypedDict):
    instance_snapshot_name: str
