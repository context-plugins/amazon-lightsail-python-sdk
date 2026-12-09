from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerServiceDeployments(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_DEPLOYMENTS = "Lightsail_20161128.GetContainerServiceDeployments"

    __str__ = str.__str__


XAmzTargetGetContainerServiceDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerServiceDeployments | str, open_enum_validator(XAmzTargetGetContainerServiceDeployments)
]
