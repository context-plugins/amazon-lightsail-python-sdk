from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.metric_name_amazon_lightsail_instances_api import MetricNameAmazonLightsailInstancesApiOrStr
from .enums.statistic_amazon_lightsail_buckets_api import StatisticAmazonLightsailBucketsApiOrStr
from .enums.unit_amazon_lightsail_instances_api import UnitAmazonLightsailInstancesApiOrStr


class GetInstanceMetricDataRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which you want to get metrics data."""

    metric_name: MetricNameAmazonLightsailInstancesApiOrStr = Field(alias="metricName")
    """The metric for which you want to return information. Valid instance metric names are listed below, along with the
    most useful statistics to include in your request, and the published unit value. BurstCapacityPercentage - The
    percentage of CPU performance available for your instance to burst above its baseline. Your instance continuously
    accrues and consumes burst capacity. Burst capacity stops accruing when your instance's BurstCapacityPercentage
    reaches 100%. For more information, see Viewing instance burst capacity in Amazon Lightsail. Statistics: The most
    useful statistics are Maximum and A"""

    period: int
    """The granularity, in seconds, of the returned data points. The StatusCheckFailed, StatusCheckFailed_Instance, and
    StatusCheckFailed_System instance metric data is available in 1-minute (60 seconds) granularity. All other instance
    metric data is available in 5-minute (300 seconds) granularity."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start time of the time period."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end time of the time period."""

    unit: UnitAmazonLightsailInstancesApiOrStr
    """The unit for the metric data request. Valid units depend on the metric data being requested. For the valid units
    to specify with each available metric, see the metricName parameter."""

    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
    """The statistic for the metric. The following statistics are available: Minimum - The lowest value observed during
    the specified period. Use this value to determine low volumes of activity for your application. Maximum - The
    highest value observed during the specified period. Use this value to determine high volumes of activity for your
    application. Sum - All values submitted for the matching metric added together. You can use this statistic to
    determine the total volume of a metric. Average - The value of Sum / SampleCount during the specified period. By
    comparing this statistic with the Minimu"""


class GetInstanceMetricDataRequestDict(TypedDict):
    instance_name: str
    metric_name: MetricNameAmazonLightsailInstancesApiOrStr
    period: int
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    unit: UnitAmazonLightsailInstancesApiOrStr
    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
