from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency import CurrencyOrStr
from .enums.pricing_unit import PricingUnitOrStr
from .time_period import TimePeriod, TimePeriodDict


class EstimateByTime(SdkBaseModel):
    usage_cost: Optional[float] = Field(default=UNSET, alias="usageCost")
    """The amount of cost or usage that's measured for the cost estimate."""

    pricing_unit: Optional[PricingUnitOrStr] = Field(default=UNSET, alias="pricingUnit")
    """The unit of measurement that's used for the cost estimate."""

    unit: Optional[float] = UNSET
    """The number of pricing units used to calculate the total number of hours. For example, 1 unit equals 1 hour."""

    currency: Optional[CurrencyOrStr] = UNSET
    """The currency of the estimate in USD."""

    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="timePeriod")


class EstimateByTimeDict(TypedDict):
    usage_cost: NotRequired[float]
    pricing_unit: NotRequired[PricingUnitOrStr]
    unit: NotRequired[float]
    currency: NotRequired[CurrencyOrStr]
    time_period: NotRequired[TimePeriodDict]
