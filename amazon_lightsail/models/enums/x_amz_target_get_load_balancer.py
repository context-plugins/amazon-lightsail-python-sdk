from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoadBalancer(str, Enum):
    LIGHTSAIL_20161128_GET_LOAD_BALANCER = "Lightsail_20161128.GetLoadBalancer"

    __str__ = str.__str__


XAmzTargetGetLoadBalancerOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoadBalancer | str, open_enum_validator(XAmzTargetGetLoadBalancer)
]
