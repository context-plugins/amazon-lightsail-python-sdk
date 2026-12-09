from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class GetInstancesResult(SdkBaseModel):
    instances: Optional[list[Instance]] = UNSET
    """An array of key-value pairs containing information about your instances."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetInstances request and specify
    the next page token using the pageToken parameter."""


class GetInstancesResultDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]
    next_page_token: NotRequired[str]
