from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateContainerServiceDeployment(str, Enum):
    LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_DEPLOYMENT = "Lightsail_20161128.CreateContainerServiceDeployment"

    __str__ = str.__str__


XAmzTargetCreateContainerServiceDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetCreateContainerServiceDeployment | str, open_enum_validator(XAmzTargetCreateContainerServiceDeployment)
]
