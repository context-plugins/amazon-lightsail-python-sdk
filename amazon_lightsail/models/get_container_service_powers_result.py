from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_power import ContainerServicePower, ContainerServicePowerDict


class GetContainerServicePowersResult(SdkBaseModel):
    powers: Optional[list[ContainerServicePower]] = UNSET
    """An array of objects that describe the powers that can be specified for a container service."""


class GetContainerServicePowersResultDict(TypedDict):
    powers: NotRequired[list[ContainerServicePowerDict]]
