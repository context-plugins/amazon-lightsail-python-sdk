from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerServicePower(SdkBaseModel):
    power_id: Optional[str] = Field(default=UNSET, alias="powerId")
    """The ID of the power (nano-1)."""

    price: Optional[float] = UNSET
    """The monthly price of the power in USD."""

    cpu_count: Optional[float] = Field(default=UNSET, alias="cpuCount")
    """The number of vCPUs included in the power."""

    ram_size_in_gb: Optional[float] = Field(default=UNSET, alias="ramSizeInGb")
    """The amount of RAM (in GB) of the power."""

    name: Optional[str] = UNSET
    """The friendly name of the power (nano)."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value indicating whether the power is active and can be specified for container services."""


class ContainerServicePowerDict(TypedDict):
    power_id: NotRequired[str]
    price: NotRequired[float]
    cpu_count: NotRequired[float]
    ram_size_in_gb: NotRequired[float]
    name: NotRequired[str]
    is_active: NotRequired[bool]
