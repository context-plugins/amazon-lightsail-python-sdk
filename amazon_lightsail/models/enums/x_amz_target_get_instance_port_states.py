from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstancePortStates(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_PORT_STATES = "Lightsail_20161128.GetInstancePortStates"

    __str__ = str.__str__


XAmzTargetGetInstancePortStatesOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstancePortStates | str, open_enum_validator(XAmzTargetGetInstancePortStates)
]
