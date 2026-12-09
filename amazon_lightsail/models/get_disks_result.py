from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk import Disk, DiskDict


class GetDisksResult(SdkBaseModel):
    disks: Optional[list[Disk]] = UNSET
    """An array of objects containing information about all block storage disks."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetDisks request and specify the
    next page token using the pageToken parameter."""


class GetDisksResultDict(TypedDict):
    disks: NotRequired[list[DiskDict]]
    next_page_token: NotRequired[str]
