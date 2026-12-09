from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationalDatabaseBundle(SdkBaseModel):
    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID for the database bundle."""

    name: Optional[str] = UNSET
    """The name for the database bundle."""

    price: Optional[float] = UNSET
    """The cost of the database bundle in US currency."""

    ram_size_in_gb: Optional[float] = Field(default=UNSET, alias="ramSizeInGb")
    """The amount of RAM in GB (for example, 2.0) for the database bundle."""

    disk_size_in_gb: Optional[int] = Field(default=UNSET, alias="diskSizeInGb")
    """The size of the disk for the database bundle."""

    transfer_per_month_in_gb: Optional[int] = Field(default=UNSET, alias="transferPerMonthInGb")
    """The data transfer rate per month in GB for the database bundle."""

    cpu_count: Optional[int] = Field(default=UNSET, alias="cpuCount")
    """The number of virtual CPUs (vCPUs) for the database bundle."""

    is_encrypted: Optional[bool] = Field(default=UNSET, alias="isEncrypted")
    """A Boolean value indicating whether the database bundle is encrypted."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value indicating whether the database bundle is active."""


class RelationalDatabaseBundleDict(TypedDict):
    bundle_id: NotRequired[str]
    name: NotRequired[str]
    price: NotRequired[float]
    ram_size_in_gb: NotRequired[float]
    disk_size_in_gb: NotRequired[int]
    transfer_per_month_in_gb: NotRequired[int]
    cpu_count: NotRequired[int]
    is_encrypted: NotRequired[bool]
    is_active: NotRequired[bool]
