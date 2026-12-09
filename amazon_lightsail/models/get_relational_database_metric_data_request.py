from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.metric_name_amazon_lightsail_relational_databases_api import (
    MetricNameAmazonLightsailRelationalDatabasesApiOrStr,
)
from .enums.statistic_amazon_lightsail_buckets_api import StatisticAmazonLightsailBucketsApiOrStr
from .enums.unit_amazon_lightsail_buckets_api import UnitAmazonLightsailBucketsApiOrStr


class GetRelationalDatabaseMetricDataRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database from which to get metric data."""

    metric_name: MetricNameAmazonLightsailRelationalDatabasesApiOrStr = Field(alias="metricName")
    """The metric for which you want to return information. Valid relational database metric names are listed below,
    along with the most useful statistics to include in your request, and the published unit value. All relational
    database metric data is available in 1-minute (60 seconds) granularity. CPUUtilization - The percentage of CPU
    utilization currently in use on the database. Statistics: The most useful statistics are Maximum and Average. Unit:
    The published unit is Percent. DatabaseConnections - The number of database connections in use. Statistics: The most
    useful statistics are Maximum and S"""

    period: int
    """The granularity, in seconds, of the returned data points. All relational database metric data is available in
    1-minute (60 seconds) granularity."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start of the time interval from which to get metric data. Constraints: Specified in Coordinated Universal
    Time (UTC). Specified in the Unix time format. For example, if you wish to use a start time of October 1, 2018, at 8
    PM UTC, then you input 1538424000 as the start time."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end of the time interval from which to get metric data. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use an end time of October 1, 2018, at 8 PM
    UTC, then you input 1538424000 as the end time."""

    unit: UnitAmazonLightsailBucketsApiOrStr
    """The unit for the metric data request. Valid units depend on the metric data being requested. For the valid units
    with each available metric, see the metricName parameter."""

    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
    """The statistic for the metric. The following statistics are available: Minimum - The lowest value observed during
    the specified period. Use this value to determine low volumes of activity for your application. Maximum - The
    highest value observed during the specified period. Use this value to determine high volumes of activity for your
    application. Sum - All values submitted for the matching metric added together. You can use this statistic to
    determine the total volume of a metric. Average - The value of Sum / SampleCount during the specified period. By
    comparing this statistic with the Minimu"""


class GetRelationalDatabaseMetricDataRequestDict(TypedDict):
    relational_database_name: str
    metric_name: MetricNameAmazonLightsailRelationalDatabasesApiOrStr
    period: int
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    unit: UnitAmazonLightsailBucketsApiOrStr
    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
