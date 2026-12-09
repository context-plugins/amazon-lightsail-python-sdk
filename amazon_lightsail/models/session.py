from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Session(SdkBaseModel):
    name: Optional[str] = UNSET
    """The session name."""

    url: Optional[str] = UNSET
    """The session URL."""

    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """When true, this Boolean value indicates the primary session for the specified resource."""


class SessionDict(TypedDict):
    name: NotRequired[str]
    url: NotRequired[str]
    is_primary: NotRequired[bool]
