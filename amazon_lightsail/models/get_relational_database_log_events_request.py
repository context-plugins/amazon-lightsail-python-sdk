from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetRelationalDatabaseLogEventsRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database for which to get log events."""

    log_stream_name: str = Field(alias="logStreamName")
    """The name of the log stream. Use the get relational database log streams operation to get a list of available log
    streams."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start of the time interval from which to get log events. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use a start time of October 1, 2018, at 8 PM
    UTC, then you input 1538424000 as the start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end of the time interval from which to get log events. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use an end time of October 1, 2018, at 8 PM
    UTC, then you input 1538424000 as the end time."""

    start_from_head: Optional[bool] = Field(default=UNSET, alias="startFromHead")
    """Parameter to specify if the log should start from head or tail. If true is specified, the log event starts from
    the head of the log. If false is specified, the log event starts from the tail of the log. For PostgreSQL, the
    default value of false is the only option available."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next or previous page of results from your request. To get a page token, perform an
    initial GetRelationalDatabaseLogEvents request. If your results are paginated, the response will return a next
    forward token and/or next backward token that you can specify as the page token in a subsequent request."""


class GetRelationalDatabaseLogEventsRequestDict(TypedDict):
    relational_database_name: str
    log_stream_name: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    start_from_head: NotRequired[bool]
    page_token: NotRequired[str]
