from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerLog(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_LOG = "Lightsail_20161128.GetContainerLog"

    __str__ = str.__str__


XAmzTargetGetContainerLogOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerLog | str, open_enum_validator(XAmzTargetGetContainerLog)
]
