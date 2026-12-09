from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLoadBalancer(str, Enum):
    LIGHTSAIL_20161128_DELETE_LOAD_BALANCER = "Lightsail_20161128.DeleteLoadBalancer"

    __str__ = str.__str__


XAmzTargetDeleteLoadBalancerOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLoadBalancer | str, open_enum_validator(XAmzTargetDeleteLoadBalancer)
]
