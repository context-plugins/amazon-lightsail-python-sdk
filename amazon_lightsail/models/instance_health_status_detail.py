from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name import NameOrStr
from .enums.status_instance_health_status_detail import StatusInstanceHealthStatusDetailOrStr


class InstanceHealthStatusDetail(SdkBaseModel):
    name: Optional[NameOrStr] = UNSET
    """The type of instance status. The only possible value is reachability."""

    status: Optional[StatusInstanceHealthStatusDetailOrStr] = UNSET
    """The status. The following values are possible: passed - The check passed. failed - The check failed. initializing
    - The check is in progress. insufficient-data - There isn't enough data yet to determine the result."""

    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="impairedSince")
    """The time when a status check failed. For an instance that was launched and impaired, this is the time when the
    instance was launched."""


class InstanceHealthStatusDetailDict(TypedDict):
    name: NotRequired[NameOrStr]
    status: NotRequired[StatusInstanceHealthStatusDetailOrStr]
    impaired_since: NotRequired[RFC3339DateTime]
