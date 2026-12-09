from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_log_event import ContainerServiceLogEvent, ContainerServiceLogEventDict


class GetContainerLogResult(SdkBaseModel):
    log_events: Optional[list[ContainerServiceLogEvent]] = Field(default=UNSET, alias="logEvents")
    """An array of objects that describe the log events of a container."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetContainerLog request and specify
    the next page token using the pageToken parameter."""


class GetContainerLogResultDict(TypedDict):
    log_events: NotRequired[list[ContainerServiceLogEventDict]]
    next_page_token: NotRequired[str]
