from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_METRIC_DATA = "Lightsail_20161128.GetInstanceMetricData"

    __str__ = str.__str__


XAmzTargetGetInstanceMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceMetricData | str, open_enum_validator(XAmzTargetGetInstanceMetricData)
]
