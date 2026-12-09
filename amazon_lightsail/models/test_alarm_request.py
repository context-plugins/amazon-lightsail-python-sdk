from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state_test_alarm_request import StateTestAlarmRequestOrStr


class TestAlarmRequest(SdkBaseModel):
    alarm_name: str = Field(alias="alarmName")
    """The name of the alarm to test."""

    state: StateTestAlarmRequestOrStr
    """The alarm state to test. An alarm has the following possible states that can be tested: ALARM - The metric is
    outside of the defined threshold. INSUFFICIENT_DATA - The alarm has just started, the metric is not available, or
    not enough data is available for the metric to determine the alarm state. OK - The metric is within the defined
    threshold."""


class TestAlarmRequestDict(TypedDict):
    alarm_name: str
    state: StateTestAlarmRequestOrStr
