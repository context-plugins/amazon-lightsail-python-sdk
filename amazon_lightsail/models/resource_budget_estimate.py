from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cost_estimate import CostEstimate, CostEstimateDict
from .enums.resource_type_amazon_lightsail_cost_estimate_api import ResourceTypeAmazonLightsailCostEstimateApiOrStr


class ResourceBudgetEstimate(SdkBaseModel):
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The resource name."""

    resource_type: Optional[ResourceTypeAmazonLightsailCostEstimateApiOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The type of resource the budget will track."""

    cost_estimates: Optional[list[CostEstimate]] = Field(default=UNSET, alias="costEstimates")
    """The cost estimate for the specified budget."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The estimate start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The estimate end time."""


class ResourceBudgetEstimateDict(TypedDict):
    resource_name: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAmazonLightsailCostEstimateApiOrStr]
    cost_estimates: NotRequired[list[CostEstimateDict]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
