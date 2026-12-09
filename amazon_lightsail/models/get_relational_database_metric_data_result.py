from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_name_get_relational_database_metric_data_result import (
    MetricNameGetRelationalDatabaseMetricDataResultOrStr,
)
from .metric_datapoint import MetricDatapoint, MetricDatapointDict


class GetRelationalDatabaseMetricDataResult(SdkBaseModel):
    metric_name: Optional[MetricNameGetRelationalDatabaseMetricDataResultOrStr] = Field(
        default=UNSET, alias="metricName"
    )
    """The name of the metric returned."""

    metric_data: Optional[list[MetricDatapoint]] = Field(default=UNSET, alias="metricData")
    """An array of objects that describe the metric data returned."""


class GetRelationalDatabaseMetricDataResultDict(TypedDict):
    metric_name: NotRequired[MetricNameGetRelationalDatabaseMetricDataResultOrStr]
    metric_data: NotRequired[list[MetricDatapointDict]]
