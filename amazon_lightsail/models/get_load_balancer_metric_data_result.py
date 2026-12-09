from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_name_get_load_balancer_metric_data_result import MetricNameGetLoadBalancerMetricDataResultOrStr
from .metric_datapoint import MetricDatapoint, MetricDatapointDict


class GetLoadBalancerMetricDataResult(SdkBaseModel):
    metric_name: Optional[MetricNameGetLoadBalancerMetricDataResultOrStr] = Field(default=UNSET, alias="metricName")
    """The name of the metric returned."""

    metric_data: Optional[list[MetricDatapoint]] = Field(default=UNSET, alias="metricData")
    """An array of objects that describe the metric data returned."""


class GetLoadBalancerMetricDataResultDict(TypedDict):
    metric_name: NotRequired[MetricNameGetLoadBalancerMetricDataResultOrStr]
    metric_data: NotRequired[list[MetricDatapointDict]]
