from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_snapshot_add_on_request import AutoSnapshotAddOnRequest, AutoSnapshotAddOnRequestDict
from .enums.add_on_type import AddOnTypeOrStr
from .stop_instance_on_idle_request import StopInstanceOnIdleRequest, StopInstanceOnIdleRequestDict


class AddOnRequest(SdkBaseModel):
    add_on_type: AddOnTypeOrStr = Field(alias="addOnType")
    """The add-on type."""

    auto_snapshot_add_on_request: Optional[AutoSnapshotAddOnRequest] = Field(
        default=UNSET, alias="autoSnapshotAddOnRequest"
    )
    stop_instance_on_idle_request: Optional[StopInstanceOnIdleRequest] = Field(
        default=UNSET, alias="stopInstanceOnIdleRequest"
    )


class AddOnRequestDict(TypedDict):
    add_on_type: AddOnTypeOrStr
    auto_snapshot_add_on_request: NotRequired[AutoSnapshotAddOnRequestDict]
    stop_instance_on_idle_request: NotRequired[StopInstanceOnIdleRequestDict]
