from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstance(str, Enum):
    LIGHTSAIL_20161128_DELETE_INSTANCE = "Lightsail_20161128.DeleteInstance"

    __str__ = str.__str__


XAmzTargetDeleteInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstance | str, open_enum_validator(XAmzTargetDeleteInstance)
]
