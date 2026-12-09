from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.unit_metric_datapoint import UnitMetricDatapointOrStr


class MetricDatapoint(SdkBaseModel):
    average: Optional[float] = UNSET
    """The average."""

    maximum: Optional[float] = UNSET
    """The maximum."""

    minimum: Optional[float] = UNSET
    """The minimum."""

    sample_count: Optional[float] = Field(default=UNSET, alias="sampleCount")
    """The sample count."""

    sum: Optional[float] = UNSET
    """The sum."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """The timestamp (1479816991.349)."""

    unit: Optional[UnitMetricDatapointOrStr] = UNSET
    """The unit."""


class MetricDatapointDict(TypedDict):
    average: NotRequired[float]
    maximum: NotRequired[float]
    minimum: NotRequired[float]
    sample_count: NotRequired[float]
    sum: NotRequired[float]
    timestamp: NotRequired[RFC3339DateTime]
    unit: NotRequired[UnitMetricDatapointOrStr]
