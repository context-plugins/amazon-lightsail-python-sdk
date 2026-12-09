from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetOpenInstancePublicPorts(str, Enum):
    LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS = "Lightsail_20161128.OpenInstancePublicPorts"

    __str__ = str.__str__


XAmzTargetOpenInstancePublicPortsOrStr: TypeAlias = Annotated[
    XAmzTargetOpenInstancePublicPorts | str, open_enum_validator(XAmzTargetOpenInstancePublicPorts)
]
