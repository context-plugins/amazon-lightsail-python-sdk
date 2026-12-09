from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAlarmsRequest(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="alarmName")
    """The name of the alarm. Specify an alarm name to return information about a specific alarm."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetAlarms request. If your results are paginated, the response will return a next page token that you can specify as
    the page token in a subsequent request."""

    monitored_resource_name: Optional[str] = Field(default=UNSET, alias="monitoredResourceName")
    """The name of the Lightsail resource being monitored by the alarm. Specify a monitored resource name to return
    information about all alarms for a specific resource."""


class GetAlarmsRequestDict(TypedDict):
    alarm_name: NotRequired[str]
    page_token: NotRequired[str]
    monitored_resource_name: NotRequired[str]
