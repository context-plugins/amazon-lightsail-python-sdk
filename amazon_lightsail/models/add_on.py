from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddOn(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the add-on."""

    status: Optional[str] = UNSET
    """The status of the add-on."""

    snapshot_time_of_day: Optional[str] = Field(default=UNSET, alias="snapshotTimeOfDay")
    """The daily time when an automatic snapshot is created. The time shown is in HH:00 format, and in Coordinated
    Universal Time (UTC). The snapshot is automatically created between the time shown and up to 45 minutes after."""

    next_snapshot_time_of_day: Optional[str] = Field(default=UNSET, alias="nextSnapshotTimeOfDay")
    """The next daily time an automatic snapshot will be created. The time shown is in HH:00 format, and in Coordinated
    Universal Time (UTC). The snapshot is automatically created between the time shown and up to 45 minutes after."""

    threshold: Optional[str] = UNSET
    """The trigger threshold of the action. This add-on only applies to Lightsail for Research resources."""

    duration: Optional[str] = UNSET
    """The amount of idle time in minutes after which your virtual computer will automatically stop. This add-on only
    applies to Lightsail for Research resources."""


class AddOnDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
    snapshot_time_of_day: NotRequired[str]
    next_snapshot_time_of_day: NotRequired[str]
    threshold: NotRequired[str]
    duration: NotRequired[str]
