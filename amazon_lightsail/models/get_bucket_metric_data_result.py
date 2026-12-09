from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_name_get_bucket_metric_data_result import MetricNameGetBucketMetricDataResultOrStr
from .metric_datapoint import MetricDatapoint, MetricDatapointDict


class GetBucketMetricDataResult(SdkBaseModel):
    metric_name: Optional[MetricNameGetBucketMetricDataResultOrStr] = Field(default=UNSET, alias="metricName")
    """The name of the metric returned."""

    metric_data: Optional[list[MetricDatapoint]] = Field(default=UNSET, alias="metricData")
    """An array of objects that describe the metric data returned."""


class GetBucketMetricDataResultDict(TypedDict):
    metric_name: NotRequired[MetricNameGetBucketMetricDataResultOrStr]
    metric_data: NotRequired[list[MetricDatapointDict]]
