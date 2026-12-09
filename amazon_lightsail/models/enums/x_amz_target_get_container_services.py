from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerServices(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_SERVICES = "Lightsail_20161128.GetContainerServices"

    __str__ = str.__str__


XAmzTargetGetContainerServicesOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerServices | str, open_enum_validator(XAmzTargetGetContainerServices)
]
