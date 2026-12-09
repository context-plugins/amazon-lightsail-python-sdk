from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReleaseStaticIp(str, Enum):
    LIGHTSAIL_20161128_RELEASE_STATIC_IP = "Lightsail_20161128.ReleaseStaticIp"

    __str__ = str.__str__


XAmzTargetReleaseStaticIpOrStr: TypeAlias = Annotated[
    XAmzTargetReleaseStaticIp | str, open_enum_validator(XAmzTargetReleaseStaticIp)
]
