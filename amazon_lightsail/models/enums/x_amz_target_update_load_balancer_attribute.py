from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLoadBalancerAttribute(str, Enum):
    LIGHTSAIL_20161128_UPDATE_LOAD_BALANCER_ATTRIBUTE = "Lightsail_20161128.UpdateLoadBalancerAttribute"

    __str__ = str.__str__


XAmzTargetUpdateLoadBalancerAttributeOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLoadBalancerAttribute | str, open_enum_validator(XAmzTargetUpdateLoadBalancerAttribute)
]
