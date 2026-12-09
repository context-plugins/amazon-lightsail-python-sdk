from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAlarms(str, Enum):
    LIGHTSAIL_20161128_GET_ALARMS = "Lightsail_20161128.GetAlarms"

    __str__ = str.__str__


XAmzTargetGetAlarmsOrStr: TypeAlias = Annotated[XAmzTargetGetAlarms | str, open_enum_validator(XAmzTargetGetAlarms)]
