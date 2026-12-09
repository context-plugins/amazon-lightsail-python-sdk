from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachStaticIp(str, Enum):
    LIGHTSAIL_20161128_DETACH_STATIC_IP = "Lightsail_20161128.DetachStaticIp"

    __str__ = str.__str__


XAmzTargetDetachStaticIpOrStr: TypeAlias = Annotated[
    XAmzTargetDetachStaticIp | str, open_enum_validator(XAmzTargetDetachStaticIp)
]
