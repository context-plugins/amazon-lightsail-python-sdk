from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PendingMaintenanceAction(SdkBaseModel):
    action: Optional[str] = UNSET
    """The type of pending database maintenance action."""

    description: Optional[str] = UNSET
    """Additional detail about the pending database maintenance action."""

    current_apply_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="currentApplyDate")
    """The effective date of the pending database maintenance action."""


class PendingMaintenanceActionDict(TypedDict):
    action: NotRequired[str]
    description: NotRequired[str]
    current_apply_date: NotRequired[RFC3339DateTime]
