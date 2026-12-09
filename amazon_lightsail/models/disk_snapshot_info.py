from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskSnapshotInfo(SdkBaseModel):
    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB (32)."""


class DiskSnapshotInfoDict(TypedDict):
    size_in_gb: NotRequired[int]
