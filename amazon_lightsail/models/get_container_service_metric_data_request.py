from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.metric_name_amazon_lightsail_container_services_api import (
    MetricNameAmazonLightsailContainerServicesApiOrStr,
)
from .enums.statistic_amazon_lightsail_buckets_api import StatisticAmazonLightsailBucketsApiOrStr


class GetContainerServiceMetricDataRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to get metric data."""

    metric_name: MetricNameAmazonLightsailContainerServicesApiOrStr = Field(alias="metricName")
    """The metric for which you want to return information. Valid container service metric names are listed below, along
    with the most useful statistics to include in your request, and the published unit value. CPUUtilization - The
    average percentage of compute units that are currently in use across all nodes of the container service. This metric
    identifies the processing power required to run containers on each node of the container service. Statistics: The
    most useful statistics are Maximum and Average. Unit: The published unit is Percent. MemoryUtilization - The average
    percentage of available mem"""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start time of the time period."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end time of the time period."""

    period: int
    """The granularity, in seconds, of the returned data points. All container service metric data is available in
    5-minute (300 seconds) granularity."""

    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
    """The statistic for the metric. The following statistics are available: Minimum - The lowest value observed during
    the specified period. Use this value to determine low volumes of activity for your application. Maximum - The
    highest value observed during the specified period. Use this value to determine high volumes of activity for your
    application. Sum - All values submitted for the matching metric added together. You can use this statistic to
    determine the total volume of a metric. Average - The value of Sum / SampleCount during the specified period. By
    comparing this statistic with the Minimu"""


class GetContainerServiceMetricDataRequestDict(TypedDict):
    service_name: str
    metric_name: MetricNameAmazonLightsailContainerServicesApiOrStr
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    period: int
    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
