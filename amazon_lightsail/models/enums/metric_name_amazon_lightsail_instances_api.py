from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameAmazonLightsailInstancesApi(str, Enum):
    """The metric for which you want to return information. Valid instance metric names are listed below, along with the
    most useful statistics to include in your request, and the published unit value. BurstCapacityPercentage - The
    percentage of CPU performance available for your instance to burst above its baseline. Your instance continuously
    accrues and consumes burst capacity. Burst capacity stops accruing when your instance's BurstCapacityPercentage
    reaches 100%. For more information, see Viewing instance burst capacity in Amazon Lightsail. Statistics: The most
    useful statistics are Maximum and A"""

    CPU_UTILIZATION = "CPUUtilization"
    NETWORK_IN = "NetworkIn"
    NETWORK_OUT = "NetworkOut"
    STATUS_CHECK_FAILED = "StatusCheckFailed"
    STATUS_CHECK_FAILED_INSTANCE = "StatusCheckFailed_Instance"
    STATUS_CHECK_FAILED_SYSTEM = "StatusCheckFailed_System"
    BURST_CAPACITY_TIME = "BurstCapacityTime"
    BURST_CAPACITY_PERCENTAGE = "BurstCapacityPercentage"
    METADATA_NO_TOKEN = "MetadataNoToken"
    DISK_READ_OPS = "DiskReadOps"
    DISK_WRITE_OPS = "DiskWriteOps"
    DISK_READ_BYTES = "DiskReadBytes"
    DISK_WRITE_BYTES = "DiskWriteBytes"
    DISK_TOTAL_READ_TIME = "DiskTotalReadTime"
    DISK_TOTAL_WRITE_TIME = "DiskTotalWriteTime"
    DISK_QUEUE_LENGTH = "DiskQueueLength"

    __str__ = str.__str__


MetricNameAmazonLightsailInstancesApiOrStr: TypeAlias = Annotated[
    MetricNameAmazonLightsailInstancesApi | str, open_enum_validator(MetricNameAmazonLightsailInstancesApi)
]
