from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoadBalancerMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_LOAD_BALANCER_METRIC_DATA = "Lightsail_20161128.GetLoadBalancerMetricData"

    __str__ = str.__str__


XAmzTargetGetLoadBalancerMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoadBalancerMetricData | str, open_enum_validator(XAmzTargetGetLoadBalancerMetricData)
]
