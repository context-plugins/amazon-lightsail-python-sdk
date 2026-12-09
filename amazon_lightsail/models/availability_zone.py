from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZone(SdkBaseModel):
    zone_name: Optional[str] = Field(default=UNSET, alias="zoneName")
    """The name of the Availability Zone. The format is us-east-2a (case-sensitive)."""

    state: Optional[str] = UNSET
    """The state of the Availability Zone."""


class AvailabilityZoneDict(TypedDict):
    zone_name: NotRequired[str]
    state: NotRequired[str]
