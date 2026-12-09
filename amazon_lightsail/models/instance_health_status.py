from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_instance_health_status import StatusInstanceHealthStatusOrStr
from .instance_health_status_detail import InstanceHealthStatusDetail, InstanceHealthStatusDetailDict


class InstanceHealthStatus(SdkBaseModel):
    status: Optional[StatusInstanceHealthStatusOrStr] = UNSET
    """The status. The following values are possible: ok - All checks are passing. The instance is reachable. impaired -
    One or more checks have failed. initializing - The instance was recently started, and the checks are in progress.
    insufficient-data - There isn't enough data yet to determine the result. not-applicable - The check doesn't apply
    because the instance isn't running."""

    details: Optional[list[InstanceHealthStatusDetail]] = UNSET
    """The system instance health or instance health."""


class InstanceHealthStatusDict(TypedDict):
    status: NotRequired[StatusInstanceHealthStatusOrStr]
    details: NotRequired[list[InstanceHealthStatusDetailDict]]
