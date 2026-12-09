from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopInstanceOnIdleRequest(SdkBaseModel):
    threshold: Optional[str] = UNSET
    """The value to compare with the duration."""

    duration: Optional[str] = UNSET
    """The amount of idle time in minutes after which your virtual computer will automatically stop."""


class StopInstanceOnIdleRequestDict(TypedDict):
    threshold: NotRequired[str]
    duration: NotRequired[str]
