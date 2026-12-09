from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_snapshot import DiskSnapshot, DiskSnapshotDict


class GetDiskSnapshotsResult(SdkBaseModel):
    disk_snapshots: Optional[list[DiskSnapshot]] = Field(default=UNSET, alias="diskSnapshots")
    """An array of objects containing information about all block storage disk snapshots."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetDiskSnapshots request and
    specify the next page token using the pageToken parameter."""


class GetDiskSnapshotsResultDict(TypedDict):
    disk_snapshots: NotRequired[list[DiskSnapshotDict]]
    next_page_token: NotRequired[str]
