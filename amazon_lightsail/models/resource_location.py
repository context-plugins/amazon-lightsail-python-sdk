from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.region_name import RegionNameOrStr


class ResourceLocation(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone. Follows the format us-east-2a (case-sensitive)."""

    region_name: Optional[RegionNameOrStr] = Field(default=UNSET, alias="regionName")
    """The Amazon Web Services Region name."""


class ResourceLocationDict(TypedDict):
    availability_zone: NotRequired[str]
    region_name: NotRequired[RegionNameOrStr]
