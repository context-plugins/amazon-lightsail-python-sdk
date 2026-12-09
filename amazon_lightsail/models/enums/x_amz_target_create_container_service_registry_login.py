from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateContainerServiceRegistryLogin(str, Enum):
    LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_REGISTRY_LOGIN = "Lightsail_20161128.CreateContainerServiceRegistryLogin"

    __str__ = str.__str__


XAmzTargetCreateContainerServiceRegistryLoginOrStr: TypeAlias = Annotated[
    XAmzTargetCreateContainerServiceRegistryLogin | str,
    open_enum_validator(XAmzTargetCreateContainerServiceRegistryLogin),
]
