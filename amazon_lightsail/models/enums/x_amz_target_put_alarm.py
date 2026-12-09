from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAlarm(str, Enum):
    LIGHTSAIL_20161128_PUT_ALARM = "Lightsail_20161128.PutAlarm"

    __str__ = str.__str__


XAmzTargetPutAlarmOrStr: TypeAlias = Annotated[XAmzTargetPutAlarm | str, open_enum_validator(XAmzTargetPutAlarm)]
