from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceState(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_STATE = "Lightsail_20161128.GetInstanceState"

    __str__ = str.__str__


XAmzTargetGetInstanceStateOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceState | str, open_enum_validator(XAmzTargetGetInstanceState)
]
