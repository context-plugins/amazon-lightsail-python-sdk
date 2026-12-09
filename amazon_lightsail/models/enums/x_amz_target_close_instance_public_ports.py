from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCloseInstancePublicPorts(str, Enum):
    LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS = "Lightsail_20161128.CloseInstancePublicPorts"

    __str__ = str.__str__


XAmzTargetCloseInstancePublicPortsOrStr: TypeAlias = Annotated[
    XAmzTargetCloseInstancePublicPorts | str, open_enum_validator(XAmzTargetCloseInstancePublicPorts)
]
