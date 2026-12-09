from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStaticIp(str, Enum):
    LIGHTSAIL_20161128_GET_STATIC_IP = "Lightsail_20161128.GetStaticIp"

    __str__ = str.__str__


XAmzTargetGetStaticIpOrStr: TypeAlias = Annotated[
    XAmzTargetGetStaticIp | str, open_enum_validator(XAmzTargetGetStaticIp)
]
