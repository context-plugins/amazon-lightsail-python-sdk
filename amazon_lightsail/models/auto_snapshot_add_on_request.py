from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoSnapshotAddOnRequest(SdkBaseModel):
    snapshot_time_of_day: Optional[str] = Field(default=UNSET, alias="snapshotTimeOfDay")
    """The daily time when an automatic snapshot will be created. Constraints: Must be in HH:00 format, and in an hourly
    increment. Specified in Coordinated Universal Time (UTC). The snapshot will be automatically created between the
    time specified and up to 45 minutes after."""


class AutoSnapshotAddOnRequestDict(TypedDict):
    snapshot_time_of_day: NotRequired[str]
