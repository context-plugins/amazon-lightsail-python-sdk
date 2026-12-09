from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstance(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE = "Lightsail_20161128.GetInstance"

    __str__ = str.__str__


XAmzTargetGetInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstance | str, open_enum_validator(XAmzTargetGetInstance)
]
