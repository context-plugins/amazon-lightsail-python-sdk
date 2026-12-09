from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_snapshot import InstanceSnapshot, InstanceSnapshotDict


class GetInstanceSnapshotResult(SdkBaseModel):
    instance_snapshot: Optional[InstanceSnapshot] = Field(default=UNSET, alias="instanceSnapshot")


class GetInstanceSnapshotResultDict(TypedDict):
    instance_snapshot: NotRequired[InstanceSnapshotDict]
