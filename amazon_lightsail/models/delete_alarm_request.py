from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAlarmRequest(SdkBaseModel):
    alarm_name: str = Field(alias="alarmName")
    """The name of the alarm to delete."""


class DeleteAlarmRequestDict(TypedDict):
    alarm_name: str
