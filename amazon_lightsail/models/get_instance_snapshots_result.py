from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_snapshot import InstanceSnapshot, InstanceSnapshotDict


class GetInstanceSnapshotsResult(SdkBaseModel):
    instance_snapshots: Optional[list[InstanceSnapshot]] = Field(default=UNSET, alias="instanceSnapshots")
    """An array of key-value pairs containing information about the results of your get instance snapshots request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetInstanceSnapshots request and
    specify the next page token using the pageToken parameter."""


class GetInstanceSnapshotsResultDict(TypedDict):
    instance_snapshots: NotRequired[list[InstanceSnapshotDict]]
    next_page_token: NotRequired[str]
