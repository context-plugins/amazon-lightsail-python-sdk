from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketBundle(SdkBaseModel):
    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID of the bundle."""

    name: Optional[str] = UNSET
    """The name of the bundle."""

    price: Optional[float] = UNSET
    """The monthly price of the bundle, in US dollars."""

    storage_per_month_in_gb: Optional[int] = Field(default=UNSET, alias="storagePerMonthInGb")
    """The storage size of the bundle, in GB."""

    transfer_per_month_in_gb: Optional[int] = Field(default=UNSET, alias="transferPerMonthInGb")
    """The monthly network transfer quota of the bundle."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """Indicates whether the bundle is active. Use for a new or existing bucket."""


class BucketBundleDict(TypedDict):
    bundle_id: NotRequired[str]
    name: NotRequired[str]
    price: NotRequired[float]
    storage_per_month_in_gb: NotRequired[int]
    transfer_per_month_in_gb: NotRequired[int]
    is_active: NotRequired[bool]
