from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonLightsailAlarmsApi(str, Enum):
    """The current state of the alarm. An alarm has the following possible states: ALARM - The metric is outside of the
    defined threshold. INSUFFICIENT_DATA - The alarm has just started, the metric is not available, or not enough data
    is available for the metric to determine the alarm state. OK - The metric is within the defined threshold."""

    OK = "OK"
    ALARM = "ALARM"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


StateAmazonLightsailAlarmsApiOrStr: TypeAlias = Annotated[
    StateAmazonLightsailAlarmsApi | str, open_enum_validator(StateAmazonLightsailAlarmsApi)
]
