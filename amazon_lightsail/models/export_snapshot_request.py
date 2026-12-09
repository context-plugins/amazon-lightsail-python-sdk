from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportSnapshotRequest(SdkBaseModel):
    source_snapshot_name: str = Field(alias="sourceSnapshotName")
    """The name of the instance or disk snapshot to be exported to Amazon EC2."""


class ExportSnapshotRequestDict(TypedDict):
    source_snapshot_name: str
