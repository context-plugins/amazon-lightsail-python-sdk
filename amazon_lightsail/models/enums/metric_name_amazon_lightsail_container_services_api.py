from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameAmazonLightsailContainerServicesApi(str, Enum):
    """The metric for which you want to return information. Valid container service metric names are listed below, along
    with the most useful statistics to include in your request, and the published unit value. CPUUtilization - The
    average percentage of compute units that are currently in use across all nodes of the container service. This metric
    identifies the processing power required to run containers on each node of the container service. Statistics: The
    most useful statistics are Maximum and Average. Unit: The published unit is Percent. MemoryUtilization - The average
    percentage of available mem"""

    CPU_UTILIZATION = "CPUUtilization"
    MEMORY_UTILIZATION = "MemoryUtilization"

    __str__ = str.__str__


MetricNameAmazonLightsailContainerServicesApiOrStr: TypeAlias = Annotated[
    MetricNameAmazonLightsailContainerServicesApi | str,
    open_enum_validator(MetricNameAmazonLightsailContainerServicesApi),
]
