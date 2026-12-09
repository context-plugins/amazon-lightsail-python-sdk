from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachInstancesFromLoadBalancer(str, Enum):
    LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER = "Lightsail_20161128.DetachInstancesFromLoadBalancer"

    __str__ = str.__str__


XAmzTargetDetachInstancesFromLoadBalancerOrStr: TypeAlias = Annotated[
    XAmzTargetDetachInstancesFromLoadBalancer | str, open_enum_validator(XAmzTargetDetachInstancesFromLoadBalancer)
]
