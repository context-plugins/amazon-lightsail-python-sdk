from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContainerService(str, Enum):
    LIGHTSAIL_20161128_DELETE_CONTAINER_SERVICE = "Lightsail_20161128.DeleteContainerService"

    __str__ = str.__str__


XAmzTargetDeleteContainerServiceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContainerService | str, open_enum_validator(XAmzTargetDeleteContainerService)
]
