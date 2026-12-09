from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameGetRelationalDatabaseMetricDataResult(str, Enum):
    """The name of the metric returned."""

    CPU_UTILIZATION = "CPUUtilization"
    DATABASE_CONNECTIONS = "DatabaseConnections"
    DISK_QUEUE_DEPTH = "DiskQueueDepth"
    FREE_STORAGE_SPACE = "FreeStorageSpace"
    NETWORK_RECEIVE_THROUGHPUT = "NetworkReceiveThroughput"
    NETWORK_TRANSMIT_THROUGHPUT = "NetworkTransmitThroughput"
    FREEABLE_MEMORY = "FreeableMemory"
    SWAP_USAGE = "SwapUsage"

    __str__ = str.__str__


MetricNameGetRelationalDatabaseMetricDataResultOrStr: TypeAlias = Annotated[
    MetricNameGetRelationalDatabaseMetricDataResult | str,
    open_enum_validator(MetricNameGetRelationalDatabaseMetricDataResult),
]
