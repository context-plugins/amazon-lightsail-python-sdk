from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocateStaticIp(str, Enum):
    LIGHTSAIL_20161128_ALLOCATE_STATIC_IP = "Lightsail_20161128.AllocateStaticIp"

    __str__ = str.__str__


XAmzTargetAllocateStaticIpOrStr: TypeAlias = Annotated[
    XAmzTargetAllocateStaticIp | str, open_enum_validator(XAmzTargetAllocateStaticIp)
]
