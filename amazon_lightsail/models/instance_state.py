from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceState(SdkBaseModel):
    code: Optional[int] = UNSET
    """The status code for the instance."""

    name: Optional[str] = UNSET
    """The state of the instance (running or pending)."""


class InstanceStateDict(TypedDict):
    code: NotRequired[int]
    name: NotRequired[str]
