from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoadBalancerTlsPolicies(str, Enum):
    LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_POLICIES = "Lightsail_20161128.GetLoadBalancerTlsPolicies"

    __str__ = str.__str__


XAmzTargetGetLoadBalancerTlsPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoadBalancerTlsPolicies | str, open_enum_validator(XAmzTargetGetLoadBalancerTlsPolicies)
]
