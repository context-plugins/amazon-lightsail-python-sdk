from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateDiskSnapshotRequest(SdkBaseModel):
    disk_name: Optional[str] = Field(default=UNSET, alias="diskName")
    """The unique name of the source disk (Disk-Virginia-1). This parameter cannot be defined together with the instance
    name parameter. The disk name and instance name parameters are mutually exclusive."""

    disk_snapshot_name: str = Field(alias="diskSnapshotName")
    """The name of the destination disk snapshot (my-disk-snapshot) based on the source disk."""

    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The unique name of the source instance (Amazon_Linux-512MB-Virginia-1). When this is defined, a snapshot of the
    instance's system volume is created. This parameter cannot be defined together with the disk name parameter. The
    instance name and disk name parameters are mutually exclusive."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateDiskSnapshotRequestDict(TypedDict):
    disk_name: NotRequired[str]
    disk_snapshot_name: str
    instance_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
