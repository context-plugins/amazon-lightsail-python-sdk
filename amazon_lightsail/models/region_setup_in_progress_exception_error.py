from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionSetupInProgressExceptionError(SdkBaseModel):
    code: Optional[str] = UNSET
    docs: Optional[str] = UNSET
    """Regions and Availability Zones for Lightsail"""

    message: Optional[str] = UNSET
    tip: Optional[str] = UNSET
    """Opt-in Regions typically take a few minutes to finish setting up before you can work with them. Wait a few
    minutes and try again."""


class RegionSetupInProgressExceptionErrorDict(TypedDict):
    code: NotRequired[str]
    docs: NotRequired[str]
    message: NotRequired[str]
    tip: NotRequired[str]
