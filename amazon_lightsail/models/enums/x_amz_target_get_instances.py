from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstances(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCES = "Lightsail_20161128.GetInstances"

    __str__ = str.__str__


XAmzTargetGetInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstances | str, open_enum_validator(XAmzTargetGetInstances)
]
