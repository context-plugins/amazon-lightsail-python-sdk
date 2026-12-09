from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoadBalancers(str, Enum):
    LIGHTSAIL_20161128_GET_LOAD_BALANCERS = "Lightsail_20161128.GetLoadBalancers"

    __str__ = str.__str__


XAmzTargetGetLoadBalancersOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoadBalancers | str, open_enum_validator(XAmzTargetGetLoadBalancers)
]
