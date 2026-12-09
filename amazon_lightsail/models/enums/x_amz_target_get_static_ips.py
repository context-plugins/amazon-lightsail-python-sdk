from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStaticIps(str, Enum):
    LIGHTSAIL_20161128_GET_STATIC_IPS = "Lightsail_20161128.GetStaticIps"

    __str__ = str.__str__


XAmzTargetGetStaticIpsOrStr: TypeAlias = Annotated[
    XAmzTargetGetStaticIps | str, open_enum_validator(XAmzTargetGetStaticIps)
]
