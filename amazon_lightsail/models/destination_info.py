from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DestinationInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the resource created at the destination."""

    service: Optional[str] = UNSET
    """The destination service of the record."""


class DestinationInfoDict(TypedDict):
    id: NotRequired[str]
    service: NotRequired[str]
