from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutInstancePublicPorts(str, Enum):
    LIGHTSAIL_20161128_PUT_INSTANCE_PUBLIC_PORTS = "Lightsail_20161128.PutInstancePublicPorts"

    __str__ = str.__str__


XAmzTargetPutInstancePublicPortsOrStr: TypeAlias = Annotated[
    XAmzTargetPutInstancePublicPorts | str, open_enum_validator(XAmzTargetPutInstancePublicPorts)
]
