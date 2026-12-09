from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_budget_estimate import ResourceBudgetEstimate, ResourceBudgetEstimateDict


class GetCostEstimateResult(SdkBaseModel):
    resources_budget_estimate: Optional[list[ResourceBudgetEstimate]] = Field(
        default=UNSET, alias="resourcesBudgetEstimate"
    )
    """Returns the estimate's forecasted cost or usage."""


class GetCostEstimateResultDict(TypedDict):
    resources_budget_estimate: NotRequired[list[ResourceBudgetEstimateDict]]
