from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm import Alarm, AlarmDict


class GetAlarmsResult(SdkBaseModel):
    alarms: Optional[list[Alarm]] = UNSET
    """An array of objects that describe the alarms."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetAlarms request and specify the
    next page token using the pageToken parameter."""


class GetAlarmsResultDict(TypedDict):
    alarms: NotRequired[list[AlarmDict]]
    next_page_token: NotRequired[str]
