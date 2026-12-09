from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerService(str, Enum):
    LIGHTSAIL_20161128_UPDATE_CONTAINER_SERVICE = "Lightsail_20161128.UpdateContainerService"

    __str__ = str.__str__


XAmzTargetUpdateContainerServiceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerService | str, open_enum_validator(XAmzTargetUpdateContainerService)
]
