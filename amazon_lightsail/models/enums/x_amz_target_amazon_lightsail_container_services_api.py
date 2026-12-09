from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailContainerServicesApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE = "Lightsail_20161128.CreateContainerService"

    __str__ = str.__str__


XAmzTargetAmazonLightsailContainerServicesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailContainerServicesApi | str,
    open_enum_validator(XAmzTargetAmazonLightsailContainerServicesApi),
]
