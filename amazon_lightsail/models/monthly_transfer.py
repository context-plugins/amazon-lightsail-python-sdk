from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MonthlyTransfer(SdkBaseModel):
    gb_per_month_allocated: Optional[int] = Field(default=UNSET, alias="gbPerMonthAllocated")
    """The amount allocated per month (in GB)."""


class MonthlyTransferDict(TypedDict):
    gb_per_month_allocated: NotRequired[int]
