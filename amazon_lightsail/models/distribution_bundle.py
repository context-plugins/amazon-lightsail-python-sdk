from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DistributionBundle(SdkBaseModel):
    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID of the bundle."""

    name: Optional[str] = UNSET
    """The name of the distribution bundle."""

    price: Optional[float] = UNSET
    """The monthly price, in US dollars, of the bundle."""

    transfer_per_month_in_gb: Optional[int] = Field(default=UNSET, alias="transferPerMonthInGb")
    """The monthly network transfer quota of the bundle."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """Indicates whether the bundle is active, and can be specified for a new or existing distribution."""


class DistributionBundleDict(TypedDict):
    bundle_id: NotRequired[str]
    name: NotRequired[str]
    price: NotRequired[float]
    transfer_per_month_in_gb: NotRequired[int]
    is_active: NotRequired[bool]
