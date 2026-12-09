from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailLoadBalancersApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_LOAD_BALANCER = "Lightsail_20161128.CreateLoadBalancer"

    __str__ = str.__str__


XAmzTargetAmazonLightsailLoadBalancersApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailLoadBalancersApi | str, open_enum_validator(XAmzTargetAmazonLightsailLoadBalancersApi)
]
