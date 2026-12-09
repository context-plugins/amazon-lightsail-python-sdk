from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_app_category import SupportedAppCategoryOrStr
from .enums.supported_platform import SupportedPlatformOrStr


class Bundle(SdkBaseModel):
    price: Optional[float] = UNSET
    """The price in US dollars (5.0) of the bundle."""

    cpu_count: Optional[int] = Field(default=UNSET, alias="cpuCount")
    """The number of vCPUs included in the bundle (2)."""

    disk_size_in_gb: Optional[int] = Field(default=UNSET, alias="diskSizeInGb")
    """The size of the SSD (30)."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The bundle ID (micro_x_x)."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type (micro)."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value indicating whether the bundle is active."""

    name: Optional[str] = UNSET
    """A friendly name for the bundle (Micro)."""

    power: Optional[int] = UNSET
    """A numeric value that represents the power of the bundle (500). You can use the bundle's power value in
    conjunction with a blueprint's minimum power value to determine whether the blueprint will run on the bundle. For
    example, you need a bundle with a power value of 500 or more to create an instance that uses a blueprint with a
    minimum power value of 500."""

    ram_size_in_gb: Optional[float] = Field(default=UNSET, alias="ramSizeInGb")
    """The amount of RAM in GB (2.0)."""

    transfer_per_month_in_gb: Optional[int] = Field(default=UNSET, alias="transferPerMonthInGb")
    """The data transfer rate per month in GB (2000)."""

    supported_platforms: Optional[list[SupportedPlatformOrStr]] = Field(default=UNSET, alias="supportedPlatforms")
    """The operating system platform (Linux/Unix-based or Windows Server-based) that the bundle supports. You can only
    launch a WINDOWS bundle on a blueprint that supports the WINDOWS platform. LINUX_UNIX blueprints require a
    LINUX_UNIX bundle."""

    supported_app_categories: Optional[list[SupportedAppCategoryOrStr]] = Field(
        default=UNSET, alias="supportedAppCategories"
    )
    """Virtual computer blueprints that are supported by a Lightsail for Research bundle. This parameter only applies to
    Lightsail for Research resources."""

    public_ipv4_address_count: Optional[int] = Field(default=UNSET, alias="publicIpv4AddressCount")
    """An integer that indicates the public ipv4 address count included in the bundle, the value is either 0 or 1."""


class BundleDict(TypedDict):
    price: NotRequired[float]
    cpu_count: NotRequired[int]
    disk_size_in_gb: NotRequired[int]
    bundle_id: NotRequired[str]
    instance_type: NotRequired[str]
    is_active: NotRequired[bool]
    name: NotRequired[str]
    power: NotRequired[int]
    ram_size_in_gb: NotRequired[float]
    transfer_per_month_in_gb: NotRequired[int]
    supported_platforms: NotRequired[list[SupportedPlatformOrStr]]
    supported_app_categories: NotRequired[list[SupportedAppCategoryOrStr]]
    public_ipv4_address_count: NotRequired[int]
