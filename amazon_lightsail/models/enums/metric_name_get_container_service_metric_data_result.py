from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameGetContainerServiceMetricDataResult(str, Enum):
    """The name of the metric returned."""

    CPU_UTILIZATION = "CPUUtilization"
    MEMORY_UTILIZATION = "MemoryUtilization"

    __str__ = str.__str__


MetricNameGetContainerServiceMetricDataResultOrStr: TypeAlias = Annotated[
    MetricNameGetContainerServiceMetricDataResult | str,
    open_enum_validator(MetricNameGetContainerServiceMetricDataResult),
]
