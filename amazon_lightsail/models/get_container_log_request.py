from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetContainerLogRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to get a container log."""

    container_name: str = Field(alias="containerName")
    """The name of the container that is either running or previously ran on the container service for which to return a
    log."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start of the time interval for which to get log data. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use a start time of October 1, 2018, at 8 PM
    UTC, specify 1538424000 as the start time. You can convert a human-friendly time to Unix time format using a
    converter like Epoch converter."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end of the time interval for which to get log data. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use an end time of October 1, 2018, at 9 PM
    UTC, specify 1538427600 as the end time. You can convert a human-friendly time to Unix time format using a converter
    like Epoch converter."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    """The pattern to use to filter the returned log events to a specific term. The following are a few examples of
    filter patterns that you can specify: To return all log events, specify a filter pattern of "". To exclude log
    events that contain the ERROR term, and return all other log events, specify a filter pattern of "-ERROR". To return
    log events that contain the ERROR term, specify a filter pattern of "ERROR". To return log events that contain both
    the ERROR and Exception terms, specify a filter pattern of "ERROR Exception". To return log events that contain the
    ERROR or the Exception term, sp"""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetContainerLog request. If your results are paginated, the response will return a next page token that you can
    specify as the page token in a subsequent request."""


class GetContainerLogRequestDict(TypedDict):
    service_name: str
    container_name: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    filter_pattern: NotRequired[str]
    page_token: NotRequired[str]
