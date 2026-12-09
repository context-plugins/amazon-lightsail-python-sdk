from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region import Region, RegionDict


class GetRegionsResult(SdkBaseModel):
    regions: Optional[list[Region]] = UNSET
    """An array of key-value pairs containing information about your get regions request."""


class GetRegionsResultDict(TypedDict):
    regions: NotRequired[list[RegionDict]]
