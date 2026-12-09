from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestAlarm(str, Enum):
    LIGHTSAIL_20161128_TEST_ALARM = "Lightsail_20161128.TestAlarm"

    __str__ = str.__str__


XAmzTargetTestAlarmOrStr: TypeAlias = Annotated[XAmzTargetTestAlarm | str, open_enum_validator(XAmzTargetTestAlarm)]
