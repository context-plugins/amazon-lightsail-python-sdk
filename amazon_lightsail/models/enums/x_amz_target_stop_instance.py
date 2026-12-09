from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopInstance(str, Enum):
    LIGHTSAIL_20161128_STOP_INSTANCE = "Lightsail_20161128.StopInstance"

    __str__ = str.__str__


XAmzTargetStopInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetStopInstance | str, open_enum_validator(XAmzTargetStopInstance)
]
