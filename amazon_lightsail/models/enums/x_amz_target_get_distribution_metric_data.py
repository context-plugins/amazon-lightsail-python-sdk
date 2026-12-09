from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDistributionMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_DISTRIBUTION_METRIC_DATA = "Lightsail_20161128.GetDistributionMetricData"

    __str__ = str.__str__


XAmzTargetGetDistributionMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetDistributionMetricData | str, open_enum_validator(XAmzTargetGetDistributionMetricData)
]
