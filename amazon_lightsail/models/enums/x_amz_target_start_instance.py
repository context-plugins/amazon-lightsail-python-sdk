from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartInstance(str, Enum):
    LIGHTSAIL_20161128_START_INSTANCE = "Lightsail_20161128.StartInstance"

    __str__ = str.__str__


XAmzTargetStartInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetStartInstance | str, open_enum_validator(XAmzTargetStartInstance)
]
