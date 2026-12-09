from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateInstanceSnapshotRequest(SdkBaseModel):
    instance_snapshot_name: str = Field(alias="instanceSnapshotName")
    """The name for your new snapshot."""

    instance_name: str = Field(alias="instanceName")
    """The Lightsail instance on which to base your snapshot."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateInstanceSnapshotRequestDict(TypedDict):
    instance_snapshot_name: str
    instance_name: str
    tags: NotRequired[list[TagModelDict]]
