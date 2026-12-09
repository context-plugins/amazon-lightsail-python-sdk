from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNamePutAlarmRequest(str, Enum):
    """The name of the metric to associate with the alarm. You can configure up to two alarms per metric. The following
    metrics are available for each resource type: Instances: BurstCapacityPercentage, BurstCapacityTime, CPUUtilization,
    NetworkIn, NetworkOut, StatusCheckFailed, StatusCheckFailed_Instance, StatusCheckFailed_System, DiskReadOps,
    DiskWriteOps, DiskReadBytes, DiskWriteBytes, DiskTotalReadTime, DiskTotalWriteTime, and DiskQueueLength. Load
    balancers: ClientTLSNegotiationErrorCount, HealthyHostCount, UnhealthyHostCount, HTTPCode_LB_4XX_Count,
    HTTPCode_LB_5XX_Count, HTTPCode_Instance_2XX_Co"""

    CPU_UTILIZATION = "CPUUtilization"
    NETWORK_IN = "NetworkIn"
    NETWORK_OUT = "NetworkOut"
    STATUS_CHECK_FAILED = "StatusCheckFailed"
    STATUS_CHECK_FAILED_INSTANCE = "StatusCheckFailed_Instance"
    STATUS_CHECK_FAILED_SYSTEM = "StatusCheckFailed_System"
    CLIENT_TLS_NEGOTIATION_ERROR_COUNT = "ClientTLSNegotiationErrorCount"
    HEALTHY_HOST_COUNT = "HealthyHostCount"
    UNHEALTHY_HOST_COUNT = "UnhealthyHostCount"
    HTTP_CODE_LB_4_XX_COUNT = "HTTPCode_LB_4XX_Count"
    HTTP_CODE_LB_5_XX_COUNT = "HTTPCode_LB_5XX_Count"
    HTTP_CODE_INSTANCE_2_XX_COUNT = "HTTPCode_Instance_2XX_Count"
    HTTP_CODE_INSTANCE_3_XX_COUNT = "HTTPCode_Instance_3XX_Count"
    HTTP_CODE_INSTANCE_4_XX_COUNT = "HTTPCode_Instance_4XX_Count"
    HTTP_CODE_INSTANCE_5_XX_COUNT = "HTTPCode_Instance_5XX_Count"
    INSTANCE_RESPONSE_TIME = "InstanceResponseTime"
    REJECTED_CONNECTION_COUNT = "RejectedConnectionCount"
    REQUEST_COUNT = "RequestCount"
    DATABASE_CONNECTIONS = "DatabaseConnections"
    DISK_QUEUE_DEPTH = "DiskQueueDepth"
    FREE_STORAGE_SPACE = "FreeStorageSpace"
    NETWORK_RECEIVE_THROUGHPUT = "NetworkReceiveThroughput"
    NETWORK_TRANSMIT_THROUGHPUT = "NetworkTransmitThroughput"
    FREEABLE_MEMORY = "FreeableMemory"
    SWAP_USAGE = "SwapUsage"
    BURST_CAPACITY_TIME = "BurstCapacityTime"
    BURST_CAPACITY_PERCENTAGE = "BurstCapacityPercentage"
    DISK_READ_OPS = "DiskReadOps"
    DISK_WRITE_OPS = "DiskWriteOps"
    DISK_READ_BYTES = "DiskReadBytes"
    DISK_WRITE_BYTES = "DiskWriteBytes"
    DISK_TOTAL_READ_TIME = "DiskTotalReadTime"
    DISK_TOTAL_WRITE_TIME = "DiskTotalWriteTime"
    DISK_QUEUE_LENGTH = "DiskQueueLength"

    __str__ = str.__str__


MetricNamePutAlarmRequestOrStr: TypeAlias = Annotated[
    MetricNamePutAlarmRequest | str, open_enum_validator(MetricNamePutAlarmRequest)
]
