from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .estimate_by_time import EstimateByTime, EstimateByTimeDict


class CostEstimate(SdkBaseModel):
    usage_type: Optional[str] = Field(default=UNSET, alias="usageType")
    """The types of usage that are included in the estimate, such as costs, usage, or data transfer."""

    results_by_time: Optional[list[EstimateByTime]] = Field(default=UNSET, alias="resultsByTime")
    """The cost estimate result that's associated with a time period."""


class CostEstimateDict(TypedDict):
    usage_type: NotRequired[str]
    results_by_time: NotRequired[list[EstimateByTimeDict]]
