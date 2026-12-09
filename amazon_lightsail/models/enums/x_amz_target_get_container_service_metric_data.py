from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerServiceMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_METRIC_DATA = "Lightsail_20161128.GetContainerServiceMetricData"

    __str__ = str.__str__


XAmzTargetGetContainerServiceMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerServiceMetricData | str, open_enum_validator(XAmzTargetGetContainerServiceMetricData)
]
