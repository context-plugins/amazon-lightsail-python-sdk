from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInstances(str, Enum):
    LIGHTSAIL_20161128_CREATE_INSTANCES = "Lightsail_20161128.CreateInstances"

    __str__ = str.__str__


XAmzTargetCreateInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInstances | str, open_enum_validator(XAmzTargetCreateInstances)
]
