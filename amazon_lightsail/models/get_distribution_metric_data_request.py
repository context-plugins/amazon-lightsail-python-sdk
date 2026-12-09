from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.metric_name_amazon_lightsail_distributions_api import MetricNameAmazonLightsailDistributionsApiOrStr
from .enums.statistic_amazon_lightsail_buckets_api import StatisticAmazonLightsailBucketsApiOrStr
from .enums.unit_amazon_lightsail_buckets_api import UnitAmazonLightsailBucketsApiOrStr


class GetDistributionMetricDataRequest(SdkBaseModel):
    distribution_name: str = Field(alias="distributionName")
    """The name of the distribution for which to get metric data. Use the GetDistributions action to get a list of
    distribution names that you can specify."""

    metric_name: MetricNameAmazonLightsailDistributionsApiOrStr = Field(alias="metricName")
    """The metric for which you want to return information. Valid distribution metric names are listed below, along with
    the most useful statistics to include in your request, and the published unit value. Requests - The total number of
    viewer requests received by your Lightsail distribution, for all HTTP methods, and for both HTTP and HTTPS requests.
    Statistics: The most useful statistic is Sum. Unit: The published unit is None. BytesDownloaded - The number of
    bytes downloaded by viewers for GET, HEAD, and OPTIONS requests. Statistics: The most useful statistic is Sum. Unit:
    The published unit is No"""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start of the time interval for which to get metric data. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use a start time of October 1, 2018, at 8 PM
    UTC, specify 1538424000 as the start time. You can convert a human-friendly time to Unix time format using a
    converter like Epoch converter."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end of the time interval for which to get metric data. Constraints: Specified in Coordinated Universal Time
    (UTC). Specified in the Unix time format. For example, if you wish to use an end time of October 1, 2018, at 9 PM
    UTC, specify 1538427600 as the end time. You can convert a human-friendly time to Unix time format using a converter
    like Epoch converter."""

    period: int
    """The granularity, in seconds, for the metric data points that will be returned."""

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


class GetDistributionMetricDataRequestDict(TypedDict):
    distribution_name: str
    metric_name: MetricNameAmazonLightsailDistributionsApiOrStr
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    period: int
    unit: UnitAmazonLightsailBucketsApiOrStr
    statistics: list[StatisticAmazonLightsailBucketsApiOrStr]
