from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameAmazonLightsailRelationalDatabasesApi(str, Enum):
    """The metric for which you want to return information. Valid relational database metric names are listed below,
    along with the most useful statistics to include in your request, and the published unit value. All relational
    database metric data is available in 1-minute (60 seconds) granularity. CPUUtilization - The percentage of CPU
    utilization currently in use on the database. Statistics: The most useful statistics are Maximum and Average. Unit:
    The published unit is Percent. DatabaseConnections - The number of database connections in use. Statistics: The most
    useful statistics are Maximum and S"""

    CPU_UTILIZATION = "CPUUtilization"
    DATABASE_CONNECTIONS = "DatabaseConnections"
    DISK_QUEUE_DEPTH = "DiskQueueDepth"
    FREE_STORAGE_SPACE = "FreeStorageSpace"
    NETWORK_RECEIVE_THROUGHPUT = "NetworkReceiveThroughput"
    NETWORK_TRANSMIT_THROUGHPUT = "NetworkTransmitThroughput"
    FREEABLE_MEMORY = "FreeableMemory"
    SWAP_USAGE = "SwapUsage"

    __str__ = str.__str__


MetricNameAmazonLightsailRelationalDatabasesApiOrStr: TypeAlias = Annotated[
    MetricNameAmazonLightsailRelationalDatabasesApi | str,
    open_enum_validator(MetricNameAmazonLightsailRelationalDatabasesApi),
]
