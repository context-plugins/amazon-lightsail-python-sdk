from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceAccessDetails(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_ACCESS_DETAILS = "Lightsail_20161128.GetInstanceAccessDetails"

    __str__ = str.__str__


XAmzTargetGetInstanceAccessDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceAccessDetails | str, open_enum_validator(XAmzTargetGetInstanceAccessDetails)
]
