from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerServicePowers(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_POWERS = "Lightsail_20161128.GetContainerServicePowers"

    __str__ = str.__str__


XAmzTargetGetContainerServicePowersOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerServicePowers | str, open_enum_validator(XAmzTargetGetContainerServicePowers)
]
